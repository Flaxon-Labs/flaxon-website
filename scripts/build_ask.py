"""Build the Ask Flaxon knowledge bank (static JSON; no AI model).

Layer 1: written answers (content/ask/answers.txt). Layer 2: documentation
sections. Layer 3: public API from the framework's generated reference.
"""

import json
import re
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
# Every framework module and management command must be findable.
MODULES = """admin application caching cli database db debugging dependency_injection events files graphql
health http integrations jinax logging mail metrics middleware openapi plugins routing security serialization
server sessions tasks testing utils validation websocket""".split()
COMMANDS = """migrate-admin-store build check typecheck makemigrations migrate sqlmigrate shell setup-admin
createsuperuser runserver""".split()
SETTINGS = """DEBUG SECRET_KEY ALLOWED_HOSTS CSRF_TRUSTED_ORIGINS DATABASE_URL TIME_ZONE ADMIN_ENABLED
CMS_ENABLED ADMIN_SERVICES_ENABLED ADMIN_STORE_BACKEND ADMIN_STORAGE_PATH STUDIO_ENABLED STUDIO_PREFIX
STUDIO_READ_ONLY""".split()


def page_url(code, pages):
    if code == "AI":
        return "ai.html"
    if code == "API":
        return "api.html"
    if code[0] in "LB":
        number = code[1:]
        prefix = "docs/learn/api-" if code[0] == "B" else "docs/learn/"
        if code == "L00":
            return "docs/learn/index.html"
        return next(p["url"] for p in pages if p["url"].startswith(f"{prefix}{number}-"))
    kind, _, term = code.partition(":")
    if kind == "D":
        return next(p["url"] for p in pages if p["url"].endswith(f"/{term}.html"))
    words = term.lower().split()
    matches = [
        p for p in pages
        if all(w in (p["title"] + " " + p["url"]).lower().replace("-", " ") for w in words)
        and not re.search(r"/(learn|reference|benchmarks|releases)/", p["url"])
    ]
    if not matches:
        raise ValueError(f"No documentation page for {code}")
    return min(matches, key=lambda p: len(p["url"]))["url"]


def written(pages):
    entries = []
    for line in (ROOT / "content/ask/answers.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        questions, rest = line.split("|", 1)
        answer, code = rest.rsplit("|", 1)
        q = [part.strip() for part in questions.split(";")]
        entries.append({"q": q, "a": answer, "url": page_url(code, pages)})
    return entries


def sections(pages):
    found = []
    for page in pages:
        if re.search(r"/(benchmarks|releases)/|api-reference", page["url"]):
            continue
        article = BeautifulSoup((ROOT / page["url"]).read_text(), "html.parser").select_one(".doc-content")
        for heading in article.select("h2[id], h3[id]"):
            text = []
            for node in heading.next_siblings:
                if getattr(node, "name", None) in ("h2", "h3"):
                    break
                if getattr(node, "name", None) in ("p", "ul", "ol"):
                    text.append(node.get_text(" ", strip=True))
            title = heading.get_text(" ", strip=True)
            if title in ("If it breaks", "Exercise", "Recap", "New words", "Code", "Run it", "What you will build"):
                continue
            found.append({"q": [f"{page['title']}: {title}"], "a": " ".join(text)[:180], "url": f"{page['url']}#{heading['id']}"})
    return found


def api_items():
    module, items = "", []
    for line in (ROOT / "content/framework/docs/ai/api-reference.md").read_text().splitlines():
        if line.startswith("## "):
            module = line.strip("# `")
        match = re.match(r"- `([A-Za-z_]\w*)(.*?)`(?: — (.*))?$", line)
        if match and module:
            name, signature, summary = match.groups()
            items.append({"q": [f"{module}.{name}"], "a": f"{name}{signature}"[:220] + (f" — {summary}" if summary else ""), "url": "api.html"})
    return items


def check_coverage(entries, api):
    text = " ".join(" ".join(e["q"]) + " " + e["a"] for e in entries).lower()
    names = " ".join(item["q"][0] for item in api).lower() + " " + text
    missing = [f"module {m}" for m in MODULES if m.replace("_", " ") not in names and m not in names]
    missing += [f"command {c}" for c in COMMANDS if c not in text]
    missing += [f"setting {s}" for s in SETTINGS if s.lower() not in text]
    if missing:
        raise ValueError("Ask Flaxon has no entry for: " + ", ".join(missing))


def build(pages):
    entries, api = written(pages), api_items()
    check_coverage(entries, api)
    folder = ROOT / "data/ask"
    folder.mkdir(parents=True, exist_ok=True)
    for name, data in (("answers", entries), ("docs", sections(pages)), ("api", api)):
        (folder / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    return len(entries), len(api)
