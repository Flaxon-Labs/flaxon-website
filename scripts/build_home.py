"""Put the home page sections and its small stylesheet into the published files.

Usage: python scripts/build_home.py   (needs Node.js for the stylesheet)
"""

import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ("hero", "features", "stats", "cta")


def main():
    content = "\n".join((ROOT / f"partials/{name}.html").read_text().strip() for name in SECTIONS)
    page = ROOT / "index.html"
    html = re.sub(
        r"(<!-- home:start[^>]*-->).*?(<!-- home:end -->)",
        lambda match: f"{match[1]}\n{content}\n{match[2]}",
        page.read_text(),
        flags=re.S,
    )
    page.write_text(html)
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "in.css"
        source.write_text("@tailwind base;\n@tailwind components;\n@tailwind utilities;\n")
        config = Path(folder) / "tailwind.config.js"
        files = [str(page), *(str(path) for path in (ROOT / "components").glob("*.html"))]
        files += [str(path) for path in (ROOT / "assets/js").glob("*.js")]
        config.write_text(f"module.exports = {{darkMode: 'class', content: {files!r}}};\n")
        subprocess.run(
            ["npx", "--yes", "tailwindcss@3.4.17", "-c", str(config), "-i", str(source),
             "-o", str(ROOT / "assets/css/home.css"), "--minify"],
            check=True,
        )


if __name__ == "__main__":
    main()
