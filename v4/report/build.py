"""Build both publication sources from the canonical GitHub manuscript."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
EVIDENCE_REVISION = "dc82160c5762ff090bb9e85eedee1b0df6bbb1bd"
BASE = f"https://github.com/TristanMiano/value_logic/blob/{EVIDENCE_REVISION}/"
MATH_FENCE = "`" * 3
FORMAL = re.compile(r"^\*\*(Theorem|Proposition|Corollary) (\d+) \((.+?)\)\.\*\* (.+)$")


def latex_block(body):
    return f"{MATH_FENCE}{{=latex}}\n{body}\n{MATH_FENCE}"


def prepare(source):
    title, subtitle, author, date, body = source.strip().split("\n\n", 4)
    assert title.startswith("# ") and subtitle.startswith("*") and subtitle.endswith("*")
    title, subtitle = title[2:], subtitle[1:-1]
    body = re.sub(r"\$\x60([^\n]*?)\x60\$", r"$\1$", body)
    body = re.sub(
        r"\]\((?!https?://|#)([^)\s]+)\)",
        lambda m: f"]({BASE}{m[1]})", body
    )
    claim_count = 0
    sections = []
    for paragraph in body.split("\n\n"):
        if paragraph.startswith(("## ", "### ")) and paragraph.endswith("?"):
            # Keep the end of a question together when a print heading wraps.
            beginning, *last_words = paragraph.rsplit(" ", 3)
            paragraph = beginning + " " + "\u00a0".join(last_words)
        match = FORMAL.fullmatch(paragraph)
        if match:
            kind, number, heading, statement = match.groups()
            claim_count += 1
            assert number == str(claim_count)
            env = kind.lower()
            opening = rf"\begin{{{env}}}[{heading}]"
            closing = rf"\end{{{env}}}"
            sections += [latex_block("\\begin{samepage}\n" + opening), statement,
                         latex_block(closing + "\n\\end{samepage}")]
        elif paragraph.startswith(MATH_FENCE + "math\n"):
            assert paragraph.endswith("\n" + MATH_FENCE)
            formula = paragraph.split("\n", 1)[1].rsplit("\n", 1)[0]
            sections.append(latex_block("\\begin{equation*}\n" + formula + "\n\\end{equation*}"))
        elif paragraph.startswith("!["):
            figure = re.search(r"/(cuts|rings)\.png\)$", paragraph)
            assert figure, "Expected a manuscript figure with an editable vector edition"
            sections.append(latex_block(r"\Needspace{.27\textheight}" + "\n" +
                                        rf"\begin{{center}}\includegraphics[width=.88\linewidth]{{{figure[1]}.pdf}}\end{{center}}"))
        elif paragraph.startswith("**Table "):
            sections += [latex_block(r"\Needspace{11\baselineskip}"), paragraph]
        elif paragraph.startswith("*Figure "):
            sections += [latex_block(r"\begin{quote}\small"), paragraph,
                         latex_block(r"\end{quote}")]
        elif paragraph.startswith("## Appendix ") or paragraph == "## Sources and attribution":
            sections += [latex_block(r"\Needspace{6\baselineskip}"), paragraph]
        elif paragraph in ("## Abstract",):
            sections.append(latex_block(r"\begin{abstract}"))
        elif paragraph.startswith("## 1. "):
            sections += [latex_block(r"\end{abstract}"), paragraph]
        else:
            sections.append(paragraph)
    assert claim_count == 6
    return (title, subtitle, author, date), "\n\n".join(sections)


def render(pandoc):
    metadata, body = prepare((ROOT / "paper_v4.md").read_text(encoding="utf-8"))
    args = [pandoc, "--from=markdown-implicit_figures-smart", "--to=latex",
            "--standalone", "--wrap=none", "--shift-heading-level-by=-1", "--template", str(HERE / "preprint.tex")]
    for key, value in zip(("title", "subtitle", "author", "date"), metadata):
        args.extend(["--metadata", f"{key}={value}"])
    result = subprocess.run(args, input=body, encoding="utf-8", capture_output=True,
                            check=True)
    # An empty paragraph would let TeX break between a lead-in and its display.
    return result.stdout.replace("\n\n\\begin{equation*}", "\n\\begin{equation*}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pandoc", default="pandoc", help="Pandoc executable, version 3.13 for pinned output")
    parser.add_argument("--tex-only", action="store_true", help="write the editable TeX without compiling")
    parser.add_argument("--check", action="store_true", help="verify that the committed TeX matches Markdown")
    args = parser.parse_args()
    tex = HERE / "paper_v4.tex"
    rendered = render(args.pandoc)
    if args.check:
        if tex.read_text(encoding="utf-8") != rendered:
            raise SystemExit("The LaTeX source differs. Rebuild from paper_v4.md.")
        print("The LaTeX source matches the canonical Markdown.")
        return
    tex.write_text(rendered, encoding="utf-8", newline="\n")
    if args.tex_only:
        return
    with tempfile.TemporaryDirectory(prefix="value-paper4-") as name:
        destination = Path(name)
        env = os.environ.copy()
        env.setdefault("SOURCE_DATE_EPOCH", "1796502510")  # Evidence revision's Unix timestamp.
        subprocess.run(["tectonic", "--outdir", str(destination), "--keep-logs",
                        tex.name], cwd=HERE, env=env, check=True)
        log = (destination / "paper_v4.log").read_text(encoding="utf-8", errors="replace")
        problems = [line for line in log.splitlines() if re.search(
            r"Overfull \\[hv]box|Missing character:|undefined references|Citation .+ undefined", line)]
        if problems:
            raise SystemExit("\n".join(problems))
        shutil.copyfile(destination / "paper_v4.pdf", ROOT / "paper_v4.pdf")
    print("Compiled paper_v4.pdf.")


if __name__ == "__main__":
    main()
