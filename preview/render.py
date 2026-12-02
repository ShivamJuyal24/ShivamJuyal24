"""Local GitHub-style review fixture. No preview-only layout primitives."""

from pathlib import Path
from markdown_it import MarkdownIt
import sys
import re


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "preview"
readme = (ROOT / "README.md").read_text(encoding="utf-8")
first_table_end = readme.index("</table>") + len("</table>")

heroes = {
    "a": readme[:first_table_end],
    "b": """<table width="100%"><tr>
<td width="64%" valign="middle"><sub>BACKEND / AI SYSTEMS &nbsp;·&nbsp; DEHRADUN, INDIA</sub>
<h1>Shivam Juyal</h1><h3>Building systems that earn their place in production.</h3>
<p>Retrieval, human-reviewed AI workflows, and the infrastructure that makes useful software reliable.</p>
<p><a href="https://shivamjuyal.vercel.app/">Portfolio ↗</a> &nbsp;·&nbsp; <a href="mailto:shivamjuyal.dev@gmail.com">Email ↗</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/shivamjuyal24/">LinkedIn ↗</a></p></td>
<td width="36%" align="right" valign="middle"><a href="https://github.com/ShivamJuyal24"><img src="https://avatars.githubusercontent.com/u/120201456?v=4" width="180" alt="Shivam Juyal’s GitHub avatar" /></a><br /><sub>SHIVAM / 2026</sub></td>
</tr></table>""",
    "c": """<table width="100%"><tr>
<td width="30%" valign="middle" align="left"><a href="https://github.com/ShivamJuyal24"><img src="https://avatars.githubusercontent.com/u/120201456?v=4" width="170" alt="Shivam Juyal’s GitHub avatar" /></a><br /><sub>DEHRADUN / INDIA</sub></td>
<td width="70%" valign="middle"><sub>SHIVAM JUYAL &nbsp; / &nbsp; ENGINEERING FIELDNOTES</sub><h1>Reliable systems.<br />Useful intelligence.</h1>
<p>I’m Shivam, a backend & AI systems engineer. I build retrieval pipelines, human-reviewed agents, and the services behind them.</p>
<p><a href="https://shivamjuyal.vercel.app/">Portfolio ↗</a> &nbsp;·&nbsp; <a href="mailto:shivamjuyal.dev@gmail.com">Email ↗</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/shivamjuyal24/">LinkedIn ↗</a></p></td>
</tr></table>""",
}

css = """
* { box-sizing: border-box; }
body { margin: 0; background: var(--page); color: var(--fg); font: 16px/1.5 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }
.frame { max-width: 1016px; margin: 24px auto; padding: 32px; border: 1px solid var(--border); border-radius: 6px; background: var(--panel); }
@media (max-width: 767px) { .frame { margin: 0; padding: 16px; border: 0; } }
.markdown-body a { color: var(--link); text-decoration: none; }
.markdown-body a:hover { text-decoration: underline; }
.markdown-body h1,.markdown-body h2,.markdown-body h3 { line-height: 1.25; font-weight: 600; margin-top: 24px; margin-bottom: 16px; }
.markdown-body h1 { font-size: 2em; padding-bottom: .3em; border-bottom: 1px solid var(--border); }
.markdown-body h2 { font-size: 1.5em; padding-bottom: .3em; border-bottom: 1px solid var(--border); }
.markdown-body h3 { font-size: 1.25em; }
.markdown-body p { margin-top: 0; margin-bottom: 16px; }
.markdown-body table { display: block; width: max-content; max-width: 100%; overflow: auto; border-spacing: 0; border-collapse: collapse; margin-top: 0; margin-bottom: 16px; }
.markdown-body table tr { background: var(--panel); border-top: 1px solid var(--border); }
.markdown-body table tr:nth-child(2n) { background: var(--stripe); }
.markdown-body table th,.markdown-body table td { padding: 6px 13px; border: 1px solid var(--border); }
.markdown-body img { max-width: 100%; background: transparent; }
.markdown-body blockquote { margin: 0 0 16px; padding: 0 1em; color: var(--muted); border-left: .25em solid var(--border); }
.markdown-body hr { height: .25em; padding: 0; margin: 24px 0; background: var(--border); border: 0; }
.markdown-body sub { font-size: 11px; color: var(--muted); }
.markdown-body br { line-height: 1.5; }
"""

themes = {
    "light": {"page": "#ffffff", "panel": "#ffffff", "stripe": "#f6f8fa", "fg": "#1f2328", "muted": "#59636e", "border": "#d1d9e0", "link": "#0969da"},
    "dark": {"page": "#0d1117", "panel": "#0d1117", "stripe": "#151b23", "fg": "#f0f6fc", "muted": "#9198a1", "border": "#3d444d", "link": "#4493f8"},
}

markdown = MarkdownIt("commonmark", {"html": True}).enable("table")
github_html = None
if "--github" in sys.argv:
    github_html = (OUTPUT / "github-rendered.html").read_text(encoding="utf-8")
    print("Final previews use GitHub's rendered Markdown HTML.")

for variant in ("a", "b", "c", "final"):
    source = readme if variant == "final" else heroes[variant] + readme[first_table_end:]
    for theme, colors in themes.items():
        vars_css = ";".join(f"--{key}:{value}" for key, value in colors.items())
        html = github_html if github_html and variant == "final" else markdown.render(source)
        if theme == "dark":
            html = html.replace('media="(prefers-color-scheme: dark)"', 'media="all"')
        else:
            html = html.replace('media="(prefers-color-scheme: dark)"', 'media="not all"')
        # The API wraps each img in a link; GitHub's themed-picture client restores
        # the picture behavior. Flatten only that wrapper for a static local preview.
        if github_html and variant == "final":
            html = re.sub(r'(<picture>\s*<source[^>]+>)\s*<a[^>]+>(<img[^>]+>)</a>', r'\1\2', html)
        page = f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><base href="../"><style>:root{{{vars_css}}}{css}</style></head><body><main class="frame markdown-body">{html}</main></body></html>'
        (OUTPUT / f"{variant}-{theme}.html").write_text(page, encoding="utf-8")
