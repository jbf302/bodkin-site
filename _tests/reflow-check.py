#!/usr/bin/env python3
"""Reflow regression check at 320x640 (WCAG 2.2 SC 1.4.10).

Run:
    python3 _tests/reflow-check.py
    BASE_URL=http://127.0.0.1:4000 python3 _tests/reflow-check.py

If BASE_URL is not set and _site/ does not exist, renders the repository's
Markdown pages with minima-compatible layout CSS and serves them locally.
"""

import functools
import http.server
import os
import re
import socketserver
import sys
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent

PAGES = [
    ("/tools/thread-calculator/", "tools/thread-calculator.md"),
    ("/tools/canvas-size-calculator/", "tools/canvas-size-calculator.md"),
    (
        "/learn/tent-stitch-basketweave-continental-half-cross/",
        "learn/tent-stitch-basketweave-continental-half-cross.md",
    ),
]

# Minimal subset of Jekyll minima 2.5 layout/typography CSS relevant to reflow.
MINIMA_CSS = """
body, h1, h2, h3, h4, h5, h6, p, blockquote, pre, hr, dl, dd, ol, ul, figure {
  margin: 0; padding: 0;
}
body {
  font: 400 16px/1.5 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  color: #111;
  background-color: #fdfdfd;
  -webkit-text-size-adjust: 100%;
  display: flex;
  min-height: 100vh;
  flex-direction: column;
}
h1, h2, h3, h4, h5, h6, p, blockquote, pre, ul, ol, dl, figure {
  margin-bottom: 15px;
}
main { display: block; }
img { max-width: 100%; vertical-align: middle; }
ul, ol { margin-left: 30px; }
a { color: #2a7ae2; text-decoration: none; }
.wrapper {
  max-width: calc(800px - (30px * 2));
  margin-right: auto;
  margin-left: auto;
  padding-right: 30px;
  padding-left: 30px;
}
.wrapper:after { content: ""; display: table; clear: both; }
@media screen and (max-width: 800px) {
  .wrapper {
    max-width: calc(800px - (30px));
    padding-right: 15px;
    padding-left: 15px;
  }
}
.site-header { border-top: 5px solid #424242; border-bottom: 1px solid #e8e8e8; min-height: 55.95px; position: relative; }
.site-title { font-size: 26px; font-weight: 300; line-height: 54px; letter-spacing: -1px; margin-bottom: 0; float: left; color: #424242; }
.page-content { padding: 30px 0; flex: 1; }
.post-title { font-size: 36px; letter-spacing: -1px; line-height: 1.15; }
@media screen and (max-width: 800px) { .post-title { font-size: 28px; } }
"""


def _strip_front_matter(text: str):
    title = "Bodkin"
    body = text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if m:
        fm = m.group(1)
        tm = re.search(r'^title:\s*"?(.+?)"?\s*$', fm, re.M)
        if tm:
            title = tm.group(1)
        body = text[m.end() :]
    return title, body


def _render_liquid_and_markdown(body: str) -> str:
    # Replace simple Jekyll relative_url filters and strip includes.
    body = re.sub(
        r"\{\{\s*'([^']+)'\s*\|\s*relative_url\s*\}\}",
        r"\1",
        body,
    )
    body = re.sub(r"\{%.*?%\}", "", body)

    # Convert simple markdown blocks outside raw HTML blocks.
    out = []
    in_list = False
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            item = _inline_md(stripped[2:])
            out.append(f"<li>{item}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if not stripped:
            out.append("")
        elif stripped.startswith("<"):
            out.append(line)
        elif stripped.startswith("## "):
            out.append(f"<h2>{_inline_md(stripped[3:])}</h2>")
        elif stripped.startswith("### "):
            out.append(f"<h3>{_inline_md(stripped[4:])}</h3>")
        else:
            out.append(f"<p>{_inline_md(stripped)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def _inline_md(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return text


def _build_temp_site(tmp_dir: Path) -> None:
    # Symlink assets so CSS, JS, and images load from the repo.
    os.symlink(REPO_ROOT / "assets", tmp_dir / "assets")
    (tmp_dir / "assets_minima.css").write_text(MINIMA_CSS, encoding="utf-8")

    for route, rel_md in PAGES:
        raw = (REPO_ROOT / rel_md).read_text(encoding="utf-8")
        title, body = _strip_front_matter(raw)
        html_body = _render_liquid_and_markdown(body)
        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="stylesheet" href="/assets_minima.css">
  <link rel="stylesheet" href="/assets/css/site.css">
</head>
<body>
  <header class="site-header" role="banner">
    <div class="wrapper"><a class="site-title" href="/">Bodkin</a></div>
  </header>
  <main class="page-content" aria-label="Content">
    <div class="wrapper">
      <article class="post">
        <header class="post-header"><h1 class="post-title">{title}</h1></header>
        <div class="post-content">
{html_body}
        </div>
      </article>
    </div>
  </main>
</body>
</html>
"""
        dest = tmp_dir / route.strip("/") / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page_html, encoding="utf-8")


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def _start_server(serve_dir: Path):
    handler = functools.partial(_QuietHandler, directory=str(serve_dir))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, f"http://127.0.0.1:{port}"


def _check_calc_controls_within_bounds(page, route: str, craft: str, errors: list):
    result = page.evaluate(
        """() => {
            const calc = document.querySelector('.calc');
            if (!calc) return { missing: true };
            const calcRect = calc.getBoundingClientRect();
            const controls = Array.from(calc.querySelectorAll('select, input'));
            return {
                calcLeft: calcRect.left,
                calcRight: calcRect.right,
                docScrollWidth: document.documentElement.scrollWidth,
                controls: controls.map(el => {
                    const r = el.getBoundingClientRect();
                    return {
                        id: el.id,
                        tag: el.tagName.toLowerCase(),
                        left: r.left,
                        right: r.right,
                        width: r.width,
                        overflowRight: r.right - calcRect.right,
                        overflowLeft: calcRect.left - r.left,
                    };
                }),
            };
        }"""
    )
    if result.get("missing"):
        errors.append(f"{route} ({craft}): .calc form not found")
        return
    if result["docScrollWidth"] > 320:
        errors.append(
            f"{route} ({craft}): documentElement.scrollWidth={result['docScrollWidth']} > 320"
        )
    for ctrl in result["controls"]:
        # Allow tiny subpixel rounding tolerance (0.5px)
        if ctrl["overflowRight"] > 0.5 or ctrl["overflowLeft"] > 0.5:
            errors.append(
                f"{route} ({craft}): #{ctrl['id']} ({ctrl['tag']}, width={ctrl['width']:.2f}px) "
                f"exceeds .calc bounds [{result['calcLeft']:.2f}, {result['calcRight']:.2f}] "
                f"at [{ctrl['left']:.2f}, {ctrl['right']:.2f}]"
            )


def main() -> int:
    base_url = os.environ.get("BASE_URL")
    httpd = None
    tmp_ctx = None

    if not base_url:
        site_dir = REPO_ROOT / "_site"
        if site_dir.is_dir():
            httpd, base_url = _start_server(site_dir)
        else:
            tmp_ctx = tempfile.TemporaryDirectory()
            tmp_dir = Path(tmp_ctx.name)
            _build_temp_site(tmp_dir)
            httpd, base_url = _start_server(tmp_dir)

    errors = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            context = browser.new_context(viewport={"width": 320, "height": 640})
            page = context.new_page()

            for route, _ in PAGES:
                page.goto(base_url + route, wait_until="networkidle")
                scroll_width = page.evaluate("document.documentElement.scrollWidth")
                if scroll_width > 320:
                    errors.append(
                        f"{route}: documentElement.scrollWidth={scroll_width} > 320"
                    )

                if route == "/tools/thread-calculator/":
                    # Check needlepoint (default) and cross-stitch modes, including longest option labels.
                    for craft in ("needlepoint", "cross"):
                        page.select_option("#t-craft", craft)
                        if craft == "needlepoint":
                            # Verify #t-thread with longest option ('persian') and #t-stitch ('tent').
                            page.select_option("#t-thread", "persian")
                            page.select_option("#t-stitch", "tent")
                        _check_calc_controls_within_bounds(page, route, craft, errors)

                elif route == "/tools/canvas-size-calculator/":
                    for craft in ("needlepoint", "cross"):
                        page.select_option("#s-craft", craft)
                        _check_calc_controls_within_bounds(page, route, craft, errors)

            # Desktop regression check: > 520px keeps .calc .row side-by-side.
            desktop_ctx = browser.new_context(viewport={"width": 1024, "height": 800})
            dpage = desktop_ctx.new_page()
            dpage.goto(base_url + "/tools/thread-calculator/", wait_until="networkidle")
            same_row = dpage.evaluate(
                """() => {
                    const row = document.querySelector('#thread-calc .row');
                    const kids = Array.from(row.children);
                    if (kids.length < 2) return false;
                    return Math.abs(kids[0].getBoundingClientRect().top - kids[1].getBoundingClientRect().top) < 2;
                }"""
            )
            if not same_row:
                errors.append(
                    "/tools/thread-calculator/ (1024px desktop): .calc .row children did not stay side-by-side"
                )

            browser.close()
    finally:
        if httpd:
            httpd.shutdown()
        if tmp_ctx:
            tmp_ctx.cleanup()

    if errors:
        print("reflow check FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("reflow ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
