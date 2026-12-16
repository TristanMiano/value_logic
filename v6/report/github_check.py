"""Optional browser check of this paper on GitHub at a published commit."""
import argparse
from pathlib import Path
import re
import subprocess

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
DOC = "paper_v6.md"
URL = "https://github.com/TristanMiano/value_logic/blob/{}/" + DOC


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD", help="Local revision already pushed to GitHub")
    parser.add_argument("--channel", help="Installed browser, e.g. msedge. Default is Playwright Chromium.")
    parser.add_argument("--screens", type=Path, help="Optional directory for display equation screenshots")
    args = parser.parse_args()
    rev = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", args.revision + "^{commit}"],
        cwd=ROOT, text=True).strip()
    src = subprocess.check_output(["git", "show", f"{rev}:{DOC}"], cwd=ROOT, encoding="utf-8")
    pairs = re.findall(r"\$\x60([^\n]*?)\x60\$|\x60{3}math\n([\s\S]*?)\x60{3}", src)
    formulas = [(a or b).strip() for a, b in pairs]
    if args.screens:
        args.screens.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, channel=args.channel)
        page = browser.new_page(viewport={"width": 1440, "height": 960})
        response = page.goto(URL.format(rev), wait_until="domcontentloaded", timeout=60000)
        assert response.ok, response.status
        article = page.locator("article.markdown-body").first
        article.wait_for()
        math = article.locator("math-renderer")
        assert math.count() == len(formulas), math.count()
        for i in range(0, len(formulas), 8):
            math.nth(i).scroll_into_view_if_needed()
            page.wait_for_timeout(80)
        article.locator("p").last.scroll_into_view_if_needed()
        page.wait_for_function("""count => document.querySelectorAll(
            'article.markdown-body math-renderer math[data-latex]').length === count""",
                               arg=len(formulas))
        actual = math.evaluate_all("""els => els.map(
            e => e.querySelector('math').getAttribute('data-latex').trim())""")
        assert actual == formulas, [i for i, (x, y) in enumerate(zip(actual, formulas)) if x != y]
        assert not article.locator("merror, [data-mjx-error], mlabeledtr").count()
        displays = article.locator("math-renderer.js-display-math")
        assert displays.count() == 21
        for i, eq in enumerate(displays.all(), 1):
            eq.scroll_into_view_if_needed()
            assert eq.evaluate("e => e.scrollWidth <= e.clientWidth + 2 && e.offsetHeight < 160"), i
            if args.screens:
                eq.screenshot(path=args.screens / f"equation-{i:02d}.png")
        figures = article.locator("img")
        assert figures.count() == 3
        for figure in figures.all():
            figure.scroll_into_view_if_needed()
            figure.evaluate("e => e.decode()")
        tables = article.locator("table")
        assert tables.evaluate_all("els => els.map(t => t.rows.length)") == [5, 4, 7, 6, 7, 6, 5, 7]
        assert article.locator("h2").count() == 12
        assert article.locator("p").last.inner_text().endswith("the tests and the remaining limits.")
        print(f"{rev} · {math.count()} formulas, 21 displays, 8 tables, 3 images, through Appendix C")
        browser.close()


if __name__ == "__main__":
    main()
