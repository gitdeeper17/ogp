"""Convert PAPER_v1.3-minimal.md to PDF via Markdown -> HTML -> WeasyPrint."""

from pathlib import Path
import markdown

SRC = Path("PAPER_v1.3-minimal.md")
CSS_PATH = Path("style.css")
OUT_HTML = Path("PAPER_v1.3-minimal.html")
OUT_PDF = Path("PAPER_v1.3-minimal.pdf")

md_text = SRC.read_text(encoding="utf-8")

# strip YAML front matter if present
if md_text.startswith("---"):
    parts = md_text.split("---", 2)
    if len(parts) == 3:
        md_text = parts[2].lstrip()

html_body = markdown.markdown(
    md_text,
    extensions=["tables", "fenced_code", "sane_lists", "attr_list", "toc"],
    output_format="html5",
)

css = CSS_PATH.read_text(encoding="utf-8")

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Operational Geometry Preservation — Pilot (v1.3-minimal)</title>
<style>{css}</style>
</head>
<body>
{html_body}
</body>
</html>
"""

OUT_HTML.write_text(html, encoding="utf-8")
print(f"wrote {OUT_HTML}")

from weasyprint import HTML
HTML(str(OUT_HTML.resolve())).write_pdf(str(OUT_PDF.resolve()))
print(f"wrote {OUT_PDF}")
