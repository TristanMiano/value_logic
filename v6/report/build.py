"""Convert the GitHub paper to editable LaTeX and compile it with Tectonic."""
from pathlib import Path
import argparse
import os
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BASE = "https://github.com/TristanMiano/value_logic/blob/63457edcda18f0a7253332f27fbfdb6cb495a9a9/"
FENCE = chr(96) * 3
# Number within the expression on GitHub. A TeX tag there can produce
# mlabeledtr rows that some browsers stack a symbol at a time.
NUMBER = re.compile(r"\\qquad\\text\{\((\d+)\)\}$")
FORMAL = re.compile(r"\*\*(Theorem|Proposition|Lemma) (\d+) \((.+?)\)\.\*\* (.+)")


def raw(body):
    return f"{FENCE}{{=latex}}\n{body}\n{FENCE}"


def table(text):
    """The eight tables contain plain text and numbers."""
    assert not re.search(r"[&#_*{}\\]", text)
    text = text.replace("%", r"\%").replace("−", r"\ensuremath{-}")
    text = text.replace("²", r"\textsuperscript{2}")
    rows = [[v.strip() for v in line.strip("|").split("|")] for line in text.splitlines()]
    n = len(rows[0])
    assert all(len(row) == n for row in rows)
    assert all(re.fullmatch(":?-+:?", v) for v in rows[1])
    cols = r"@{\extracolsep{\fill}}l" + "r" * (n-1) + "@{}"
    out = [r"\par\smallskip\centering\renewcommand{\arraystretch}{1.14}",
           r"\setlength{\tabcolsep}{2pt}\begin{tabular*}{\linewidth}{" + cols + "}",
           r"\toprule", r"\bfseries " + r" & \bfseries ".join(rows[0]) + r"\\", r"\midrule"]
    out.extend(" & ".join(row) + r"\\" for row in rows[2:])
    out += [r"\bottomrule\end{tabular*}", r"\end{illustration}"]
    return raw("\n".join(out))


def prepare(source):
    title, lead, author, date, body = source.strip().split("\n\n", 4)
    assert title.startswith("# ") and lead.startswith("**Yes") and date.startswith("*")
    title, date = title[2:], date[1:-1]
    blocks = [raw(r"\begingroup\setlength{\parindent}{0pt}"), lead,
              raw(r"\par\medskip{\sffamily\color{ink}"+author+r"}\par\endgroup")]
    body = re.sub(r"\$\x60([^\n]*?)\x60\$", r"$\1$", body)
    body = re.sub(r"\]\((?!https?://|#)([^)\s]+)\)", lambda m: f"]({BASE}{m[1]})", body)
    nums, figs, tabs = [], [], []
    for para in body.split("\n\n"):
        match = FORMAL.fullmatch(para)
        if match:
            kind, num, desc, claim = match.groups()
            nums.append(int(num))
            env = kind.lower()
            blocks += [raw(r"\Needspace{4\baselineskip}" + "\n" +
                           rf"\begin{{{env}}}[{desc}]"), claim, raw(rf"\end{{{env}}}")]
        elif para.startswith(FENCE+"math\n"):
            assert para.endswith("\n"+FENCE)
            body = para.split("\n", 1)[1].rsplit("\n", 1)[0]
            label = NUMBER.search(body)
            assert label and r"\tag" not in body
            body = body[:label.start()] + rf"\tag{{{label[1]}}}"
            blocks.append(raw("\\begin{equation*}\n"+body+"\n\\end{equation*}"))
        elif para.startswith("!["):
            name = re.search(r"v6/report/(offers|reuse|moves)\.png\)$", para)[1]
            figs.append(name)
            blocks.append(raw(r"\begin{illustration}\centering" + "\n" +
                              rf"\includegraphics[width=.97\linewidth]{{{name}.pdf}}" +
                              "\n" + r"\par\small\raggedright"))
        elif para.startswith("*Figure "):
            blocks.extend([para, raw(r"\end{illustration}")])
        elif para.startswith("**Table "):
            tabs.append(int(para.split()[1].strip(".*")))
            blocks += [raw(r"\begin{illustration}\small"), para]
        elif para.startswith("|"):
            blocks.append(table(para))
        else:
            if para.startswith(("## Appendix ", "## 3. ", "## 9. ")):
                blocks.append(raw(r"\clearpage"))
            if para.startswith(("## ", "### ")):
                blocks.append(raw(r"\Needspace{6\baselineskip}"))
                first, *tail = para.rsplit(" ", 2)
                para = first + " " + "\u00a0".join(tail)
            blocks.append(para)
    assert nums == list(range(1, 6)) and tabs == list(range(1, 9))
    assert figs == ["offers", "reuse", "moves"]
    assert re.findall(r"\\tag\{(\d+)\}", "\n".join(blocks)) == list(map(str, range(1, 22)))
    return (title, author, date), "\n\n".join(blocks)


def render(pandoc):
    metadata, body = prepare((ROOT / "paper_v6.md").read_text(encoding="utf-8"))
    args = [pandoc, "--from=markdown-implicit_figures-smart", "--to=latex",
            "--standalone", "--wrap=none", "--shift-heading-level-by=-1",
            "--template", str(HERE / "preprint.tex")]
    for key, value in zip(("title", "author", "date"), metadata):
        args.extend(["--metadata", f"{key}={value}"])
    result = subprocess.run(args, input=body, encoding="utf-8", capture_output=True)
    if result.stderr:
        print(result.stderr)
    result.check_returncode()
    output = result.stdout.replace("\n\n\\begin{equation*}", "\n\\begin{equation*}")
    return output


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pandoc", default="pandoc")
    p.add_argument("--tex-only", action="store_true")
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    tex = HERE / "paper_v6.tex"
    output = render(args.pandoc)
    if args.check:
        if tex.read_text(encoding="utf-8") != output:
            raise SystemExit("Rebuild from paper_v6.md")
        print("The editable TeX matches the Markdown, including 5 numbered claims and 21 equation tags.")
        return
    tex.write_text(output, encoding="utf-8", newline="\n")
    if args.tex_only:
        return
    with tempfile.TemporaryDirectory(prefix="value-paper6-") as folder:
        dest = Path(folder)
        env = os.environ.copy()
        env.setdefault("SOURCE_DATE_EPOCH", "1797380000")
        subprocess.run(["tectonic", "--outdir", str(dest), "--keep-logs", tex.name],
                       cwd=HERE, env=env, check=True)
        log = (dest / "paper_v6.log").read_text(encoding="utf-8", errors="replace")
        errors = [line for line in log.splitlines() if re.search(
            r"Overfull \\[hv]box|Missing character:|undefined references|Citation .+ undefined", line)]
        if errors:
            raise SystemExit("\n".join(errors))
        shutil.copyfile(dest / "paper_v6.pdf", ROOT / "paper_v6.pdf")
    print("Compiled paper_v6.pdf")


if __name__ == "__main__":
    main()
