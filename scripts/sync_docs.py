#!/usr/bin/env python3
"""Sync a framework checkout once, then rebuild the static docs offline.

Usage: python scripts/sync_docs.py --source ../flaxon
       python scripts/sync_docs.py
"""

from __future__ import annotations

import argparse
import ast
import html
import json
import posixpath
import re
import shutil
import subprocess
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from build_game_guide import build_game_guide

import markdown
from bs4 import BeautifulSoup
from build_ask import build as build_ask
from markdownify import markdownify

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content/framework"
REPO = "https://github.com/aldanedev-create/flaxon"
VERSION = "0.4.0"  # Latest Flaxon release on PyPI. Change it here.
SITE = "https://flaxon-website.vercel.app"
ALIASES = {
    "docs/index.md": "docs/getting-started/index.html",
    "docs/installation.md": "docs/getting-started/installation.html",
    "docs/quickstart.md": "docs/getting-started/quickstart.html",
    "docs/getting-started.md": "docs/getting-started/project-setup.html",
    "docs/mail.md": "docs/guides/mail.html",
    "docs/ecosystem.md": "docs/guides/ecosystem.html",
    "docs/guides/mobile-developement.md": "docs/guides/mobile-backends.html",
    "docs/examples/android-Development.md": "docs/examples/android-backend.html",
    "README.md": "docs/reference/framework-overview.html",
    "CHANGELOG.md": "docs/changelog.html",
    "CONTRIBUTING.md": "docs/reference/framework-contributing.html",
    "SECURITY.md": "docs/reference/security-policy.html",
    "SECURITY_HARDENING.md": "docs/reference/security-hardening.html",
    "benchmarks/README.md": "docs/reference/benchmarks.html",
    "ROADMAP.md": "docs/reference/roadmap.html",
    "SUPPORT.md": "docs/reference/support.html",
    "CODE_OF_CONDUCT.md": "docs/reference/code-of-conduct.html",
    "tests/expanded/README.md": "docs/reference/expanded-tests.html",
}
for name in ["routing", "requests", "responses", "middleware", "validation"]:
    ALIASES[f"docs/guides/{name}.md"] = f"docs/core-concepts/{name}.html"
GROUPS = [
    "Getting started",
    "Full-stack course",
    "Core concepts",
    "Feature guides",
    "Admin and CMS",
    "API reference",
    "Examples",
    "Runnable projects",
    "Lessons",
    "VS Code extension",
    "Operations and reference",
    "Website guides",
]


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def target_path(source):
    if source in ALIASES:
        return ALIASES[source]
    path = Path(source)
    if source.startswith("docs/vs Code (Extension)/"):
        parts = ["docs", "editor", *path.parts[2:]]
    elif source.startswith("examples/"):
        parts = ["docs", "projects", *path.parts[1:]]
    else:
        parts = list(path.parts)
    stem = Path(parts[-1]).stem
    parts[-1] = (
        "index.html" if stem.lower() in ("readme", "index") else slug(stem) + ".html"
    )
    return "/".join([slug(p) for p in parts[:-1]] + [parts[-1]])


def section(source, url):
    if "/fullstack/" in url:
        return "Full-stack course"
    if source in {
        "docs/architecture.md", "docs/configuration.md",
        "docs/guides/authentication.md", "docs/guides/authorization.md",
        "docs/guides/databases.md", "docs/guides/Modules.md",
        "docs/guides/jinax.md", "docs/guides/websockets.md",
        "docs/guides/tasks.md", "docs/guides/testing.md",
    } or "/core-concepts/" in url:
        return "Core concepts"
    if "/getting-started/" in url or source == "docs/philosophy.md":
        return "Getting started"
    if "/api/" in url:
        return "API reference"
    if "/editor/" in url:
        return "VS Code extension"
    if "/lessons/" in url:
        return "Lessons"
    if "/projects/" in url:
        return "Runnable projects"
    if "/examples/" in url:
        return "Examples"
    if any(s in source.lower() for s in ["admin", "cms", "microservices"]):
        return "Admin and CMS"
    if "/guides/" in url:
        return "Feature guides"
    return "Operations and reference"


WEBSITE_REPO = "https://github.com/Flaxon-Labs/flaxon-website"
# Sidebar order. The first matching pattern decides a page's group.
NAV_ORDER = [
    "Learn", "Getting Started", "The Basics", "Interfaces", "Database", "Security",
    "Admin and CMS", "Digging Deeper", "Testing and Debugging", "CLI Reference",
    "API Reference", "Examples", "About the project",
]
NAV_RULES = [
    ("About the project", r"benchmarks/|/releases/|/reference/(?!security-hardening)|changelog|roadmap|updates|audit|tech-passport|contributing"),
    ("Learn", r"/learn/|/fullstack/|/tutorial|/lessons/"),
    ("Examples", r"/examples/|/projects/"),
    ("API Reference", r"/api/"),
    ("CLI Reference", r"/cli|command|cheatsheet|/editor/"),
    ("Testing and Debugging", r"test|debug|typecheck"),
    ("Admin and CMS", r"admin|cms|microservice"),
    ("Security", r"security|auth|session"),
    ("Database", r"database|orm\b|orm[-.]|studio|migrat"),
    ("Interfaces", r"jinax|teloce|typescript|spa\b|spa[-.]|pwa|ssr|html-routing"),
    ("Getting Started", r"getting-started|install|quickstart|config|deploy|structure|template|upgrade|philosophy|architecture"),
    ("The Basics", r"routing|request|response|validation|error|static|logging|json"),
]
FIRST_PAGES = ["index", "installation", "quickstart", "project-setup", "configuration", "deployment"]
POPULAR = [
    "docs/getting-started/installation.html", "docs/getting-started/quickstart.html",
    "docs/core-concepts/routing.html", "docs/core-concepts/validation.html",
    "docs/guides/databases.html", "docs/guides/authentication.html",
    "docs/guides/admin-cms.html", "docs/deployment.html",
]


def nav_group(url):
    return next((name for name, pattern in NAV_RULES if re.search(pattern, url)), "Digging Deeper")


def learn_pages():
    """Build lesson pages from content/learn, inserting the tested code and output."""
    source = ROOT / "content/learn"
    order = lambda p: (p.stem != "index", p.stem.startswith("api-"), p.stem)
    files = sorted(source.glob("*.md"), key=order)
    titles = {f.stem: f.read_text().splitlines()[0].lstrip("# ") for f in files}
    lessons = [f.stem for f in files if f.stem[:2].isdigit()]

    def listing(stems):
        return "\n".join(f"- [{titles[s]}]({s}.html)" for s in stems)

    pages = []
    for path in files:
        number = path.stem[:2] if path.stem[:2].isdigit() else path.stem.replace("-", "")[:5]
        folder = source / "code" / number
        text = re.sub(r"@@file (\S+?)@@", lambda m: (folder / m.group(1)).read_text().rstrip(), path.read_text())
        text = re.sub(r"@@lessons (\d+)-(\d+)@@", lambda m: listing(lessons[int(m[1]) - 1 : int(m[2])]), text)
        text = text.replace("@@backend@@", listing([f.stem for f in files if f.stem.startswith("api-")]))
        url = f"docs/learn/{path.stem}.html"
        body = markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "md_in_html"])
        if path.stem != "index":
            body += f'<p><button type="button" class="lesson-done" data-lesson="{path.stem}">Mark as done</button> <a href="index.html">All lessons</a></p>'
            if path.stem.isdigit() or path.stem[:2].isdigit():
                zip_path = ROOT / "downloads/learn" / f"lesson-{number}.zip"
                if folder.is_dir():
                    zip_path.parent.mkdir(parents=True, exist_ok=True)
                    with zipfile.ZipFile(zip_path, "w") as archive:
                        for item in sorted(folder.rglob("*")):
                            if item.is_file() and item.name not in ("demo.py", "output.txt") and "__pycache__" not in item.parts:
                                info = zipfile.ZipInfo(item.relative_to(folder).as_posix(), (2026, 1, 1, 0, 0, 0))
                                archive.writestr(info, item.read_bytes())
                    body += f'<p><a href="../../downloads/learn/{zip_path.name}" download>Download this lesson\'s code</a></p>'
        pages.append({"url": url, "title": titles[path.stem], "source": "website", "section": "Learn", "body": body, "edit": f"content/learn/{path.name}"})
    return pages


def navigation(entries):
    """Group every page for the sidebar, in reading order."""
    groups = {name: [] for name in NAV_ORDER}
    for entry in entries:
        groups[nav_group(entry["url"])].append(entry)
    groups["Learn"].sort(key=lambda e: "/learn/" not in e["url"])
    for name, items in groups.items():
        if name == "Getting Started":
            items.sort(key=lambda e: FIRST_PAGES.index(Path(e["url"]).stem) if Path(e["url"]).stem in FIRST_PAGES else len(FIRST_PAGES))
    return groups


def markdown_url(url):
    return url[: -len(".html")] + ".md"


def edit_url(entry):
    source = entry.get("edit") or entry.get("source")
    if not source:
        return None
    if entry.get("edit"):
        return f"{WEBSITE_REPO}/edit/main/{quote(source)}"
    if (ROOT / "content/overrides" / source).exists():
        return f"{WEBSITE_REPO}/edit/main/content/overrides/{quote(source)}"
    return f"{REPO}/edit/main/{quote(source)}"


def page_tools(entry, groups):
    """Markdown actions, previous/next and feedback around a documentation page."""
    page = entry["url"]
    group = nav_group(page)
    items = groups.get(group, [])
    index = next((i for i, e in enumerate(items) if e["url"] == page), None)
    if index is None:
        return "", "", None
    md = posixpath.basename(markdown_url(page))
    prompt = quote(f"Read {SITE}/{markdown_url(page)} and help me understand it.")
    actions = (
        f'<div class="doc-actions"><button type="button" class="copy-markdown" data-src="{md}">Copy as Markdown</button>'
        f'<a href="{md}">View Markdown</a>'
        f'<a href="https://claude.ai/new?q={prompt}" target="_blank" rel="noopener">Ask Claude</a>'
        f'<a href="https://chatgpt.com/?q={prompt}" target="_blank" rel="noopener">Ask ChatGPT</a></div>'
    )
    pager = '<nav class="doc-pager" aria-label="Previous and next page">'
    for offset, label, css in ((-1, "Previous", "prev"), (1, "Next", "next")):
        if 0 <= index + offset < len(items):
            other = items[index + offset]
            pager += f'<a class="{css}" href="{relative(other["url"], page)}"><span>{label}</span>{html.escape(other["title"])}</a>'
    pager += "</nav>"
    links = []
    if edit_url(entry):
        links.append(f'<a href="{edit_url(entry)}">Edit this page on GitHub</a>')
    title = quote(f"Docs problem: {page}")
    links.append(f'<a href="{WEBSITE_REPO}/issues/new?title={title}">Report a problem with this page</a>')
    return actions, pager + f'<p class="doc-feedback">{" · ".join(links)}</p>', group


def write_markdown(entry):
    """Publish a page's Markdown beside its HTML, at the same address ending in .md."""
    soup = BeautifulSoup((ROOT / entry["url"]).read_text(), "html.parser")
    article = soup.select_one(".doc-content")
    for node in article.select(".doc-source, .doc-version-note"):
        node.decompose()

    def language(node):
        code = node.find("code")
        classes = (code.get("class") if code else None) or []
        return next((c[9:] for c in classes if c.startswith("language-")), "")

    text = markdownify(str(article), heading_style="ATX", code_language_callback=language)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    (ROOT / markdown_url(entry["url"])).write_text(text + "\n")


# Duplicate pages, appended to one page each. Old addresses redirect in vercel.json.
MERGED = {
    "docs/getting Starting.md": "docs/getting-started.md",
    "docs/lessons/Platform-Deployment.md": "docs/deployment.md",
    "docs/lessons/Admin cheatsheet.md": "docs/cheatsheet.md",
    "docs/lessons/Flaxon Cheat Sheet.md": "docs/cheatsheet.md",
    "docs/lessons/vscode Cheatsheet.md": "docs/vs Code (Extension)/Quick Cheat Sheet.md",
}


def demote_headings(text):
    """Push headings down one level, leaving '#' comments inside code blocks alone."""
    fenced = False
    lines = []
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced and re.match(r"#{1,5}\s", line):
            line = "#" + line
        lines.append(line)
    return "\n".join(lines)


def relative(url, page):
    return posixpath.relpath(url, posixpath.dirname(page) or ".")


def resolve_symbol(checkout, symbol, visited=None):
    """Resolve Python re-exports without importing application code or drivers."""
    visited = set() if visited is None else visited
    if symbol in visited:
        return None
    visited.add(symbol)
    parts = symbol.split(".")
    for end in range(len(parts), 0, -1):
        module = ".".join(parts[:end])
        base = checkout / "src" / Path(*parts[:end])
        file = base.with_suffix(".py")
        package = False
        if not file.exists():
            file = base / "__init__.py"
            package = True
        if not file.exists():
            continue
        try:
            tree = ast.parse(file.read_text())
        except SyntaxError:
            return None
        nodes = tree.body
        remaining = parts[end:]
        if not remaining:
            return None
        node = None
        for index, name in enumerate(remaining):
            node = next(
                (
                    n
                    for n in nodes
                    if isinstance(
                        n, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
                    )
                    and n.name == name
                ),
                None,
            )
            if node is not None:
                nodes = getattr(node, "body", [])
                continue
            if index:
                return None
            for statement in nodes:
                if isinstance(statement, ast.ImportFrom):
                    alias = next(
                        (a for a in statement.names if (a.asname or a.name) == name),
                        None,
                    )
                    if not alias:
                        continue
                    if statement.level:
                        package_parts = (
                            module.split(".") if package else module.split(".")[:-1]
                        )
                        prefix = package_parts[
                            : len(package_parts) - statement.level + 1
                        ]
                        destination = ".".join(
                            prefix
                            + ([statement.module] if statement.module else [])
                            + [alias.name]
                            + remaining[1:]
                        )
                    else:
                        destination = ".".join(
                            ([statement.module] if statement.module else [])
                            + [alias.name]
                            + remaining[1:]
                        )
                    return resolve_symbol(checkout, destination, visited)
            # Admin exposes microservice types lazily via __getattr__.
            exports = next(
                (
                    n
                    for n in nodes
                    if isinstance(n, ast.Assign)
                    and any(
                        isinstance(t, ast.Name) and t.id == "_MICROSERVICE_EXPORTS"
                        for t in n.targets
                    )
                ),
                None,
            )
            if exports and name in ast.literal_eval(exports.value):
                return resolve_symbol(
                    checkout, module + ".microservices." + ".".join(remaining), visited
                )
            return None
        return file, node
    return None


def signature(node):
    if isinstance(node, ast.ClassDef):
        init = next(
            (
                n
                for n in node.body
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                and n.name == "__init__"
            ),
            None,
        )
        if init:
            return f"{node.name}({ast.unparse(init.args)})"
        return f"class {node.name}"
    returns = " -> " + ast.unparse(node.returns) if node.returns else ""
    return (
        "async " if isinstance(node, ast.AsyncFunctionDef) else ""
    ) + f"def {node.name}({ast.unparse(node.args)}){returns}"


def api_fragment(checkout, symbol, commit):
    resolved = resolve_symbol(checkout, symbol)
    source_url = f"{REPO}/tree/{commit}/src/flaxon"
    if resolved is None:
        # The source docs sometimes refer to historical names. Preserve the
        # explanation and link to source instead of inventing a live signature.
        return f'<p class="source-reference"><code>{html.escape(symbol)}</code> — <a href="{source_url}">Browse the framework source</a>. This name is not exported by the synced revision.</p>'
    file, node = resolved
    source_url = f"{REPO}/blob/{commit}/{quote(file.relative_to(checkout).as_posix())}#L{node.lineno}"
    doc = ast.get_docstring(node) or ""
    rendered = (
        markdown.markdown(doc, extensions=["fenced_code", "tables"]) if doc else ""
    )
    block = f'<div class="api-symbol"><pre><code class="language-python">{html.escape(signature(node))}</code></pre>{rendered}<p><a href="{source_url}">View implementation</a></p>'
    if isinstance(node, ast.ClassDef):
        methods = [
            n
            for n in node.body
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
            and not n.name.startswith("_")
        ]
        if methods:
            block += "<details><summary>Public methods and properties</summary>"
            for method in methods:
                block += f'<h4><code>{html.escape(method.name)}</code></h4><pre><code class="language-python">{html.escape(signature(method))}</code></pre>'
                text = ast.get_docstring(method)
                if text:
                    block += markdown.markdown(
                        text, extensions=["fenced_code", "tables"]
                    )
            block += "</details>"
    return block + "</div>"


def sync(checkout, revision=None):
    checkout = checkout.resolve()
    commit = subprocess.check_output(
        ["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True
    ).strip()
    commit = revision or commit
    # Every tracked Markdown document belongs in the published inventory.
    tracked = subprocess.check_output(
        ["git", "-C", str(checkout), "ls-files", "-z", "*.md"], text=True
    ).split("\0")
    # Internal notes and contributor instructions stay in the repository only.
    sources = [
        checkout / path
        for path in sorted(tracked)
        if path and path != "AGENTS.md" and not path.startswith("docs/internal/")
    ]
    entries = []
    symbols = {}
    outputs = set()
    for file in sources:
        path = file.relative_to(checkout).as_posix()
        text = file.read_text()
        destination = CONTENT / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(file, destination)
        url = target_path(path)
        if url in outputs:
            raise ValueError(f"Colliding doc URL: {url}")
        outputs.add(url)
        heading = re.search(r"^#\s+(.+)$", text, re.M)
        title = (
            heading.group(1).strip()
            if heading
            else Path(path).stem.replace("-", " ").title()
        )
        title = re.sub(r"[*`]", "", title)
        if path == "docs/guides/Teloce-Spa.md":
            title = "Teloce SPA integration"
        entries.append(
            {"source": path, "url": url, "title": title, "section": section(path, url)}
        )
        for symbol in re.findall(r"^:::\s+(\S+)\s*$", text, re.M):
            symbols[symbol] = api_fragment(checkout, symbol, commit)
    shutil.copyfile(checkout / "llms-full.txt", CONTENT / "llms-full.txt")
    manifest = {
        "repository": REPO,
        "commit": commit,
        "lastmod": datetime.fromisoformat(subprocess.check_output(["git", "-C", str(checkout), "show", "-s", "--format=%cI", "HEAD"], text=True).strip()).astimezone(timezone.utc).date().isoformat(),
        "pages": entries,
        "api_symbols": symbols,
    }
    (CONTENT / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    )
    print(
        f"Synced {len(entries)} Markdown documents and {len(symbols)} API symbols from {commit[:12]}"
    )


def rewrite_links(soup, entry, mapping, manifest):
    source = entry["source"]
    commit = manifest["commit"]
    for element in soup.select("[href], [src]"):
        attr = "href" if element.has_attr("href") else "src"
        value = element.get(attr)
        parsed = urlsplit(value)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        path = unquote(parsed.path)
        resolved = (
            posixpath.normpath(posixpath.join(posixpath.dirname(source), path))
            if not path.startswith("/")
            else path.lstrip("/")
        )
        if resolved in mapping:
            value = relative(mapping[resolved], entry["url"])
        elif resolved + "/README.md" in mapping:
            value = relative(mapping[resolved + "/README.md"], entry["url"])
        elif resolved + "/index.md" in mapping:
            value = relative(mapping[resolved + "/index.md"], entry["url"])
        elif path.startswith("/assets/") and (ROOT / path.lstrip("/")).exists():
            value = relative(path.lstrip("/"), entry["url"])
        else:
            # Code files and downloadable project assets remain at their pinned source.
            value = f"{manifest['repository']}/{'raw' if attr == 'src' else 'blob'}/{commit}/{quote(resolved)}"
        if parsed.query:
            value += "?" + parsed.query
        if parsed.fragment:
            value += "#" + parsed.fragment
        element[attr] = value


def page_shell(entry, body, manifest=None, groups=None):
    page = entry["url"]
    title = html.escape(entry["title"])
    r = lambda p: relative(p, page)
    parsed = BeautifulSoup(body, "html.parser")
    ids = {n["id"] for n in parsed.select("[id]")}
    for heading in parsed.select("h1,h2,h3,h4"):
        if not heading.get("id"):
            base = slug(heading.get_text(" ", strip=True)) or "section"
            identity = base
            suffix = 2
            while identity in ids:
                identity = f"{base}-{suffix}"
                suffix += 1
            heading["id"] = identity
            ids.add(identity)
    for element in parsed.select("[href], [src]"):
        attr = "href" if element.has_attr("href") else "src"
        value = element[attr]
        if value.startswith("/") and not value.startswith("//"):
            url = urlsplit(value)
            target = url.path.lstrip("/") or "index.html"
            element[attr] = (
                relative(target, page)
                + ("?" + url.query if url.query else "")
                + ("#" + url.fragment if url.fragment else "")
            )
    body = str(parsed)
    source_note = ""
    if manifest:
        path = entry["source"]
        source_url = f"{manifest['repository']}/blob/{manifest['commit']}/{quote(path)}"
        source_note = f'<p class="doc-version-note">Flaxon {VERSION} and Teloce-Py {VERSION} are available on PyPI. Release instructions are maintained on this site; source links identify the framework snapshot. <a href="{r("docs/guides/latest-upgrade.html")}">Check version and upgrade guidance</a>.</p><p class="doc-source"><a href="{source_url}">Framework source</a> · <a href="{r(("content/overrides/" if (ROOT / "content/overrides" / path).exists() else "content/framework/") + path)}" download>Markdown</a></p>'
    actions, after, group = page_tools(entry, groups) if groups else ("", "", None)
    crumb = f"<span>{group}</span><span aria-hidden=\"true\"> / </span>" if group else ""
    output = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{title} — Flaxon, the Python full-stack framework with Teloce, Jinax, Admin and CMS.">
<meta name="theme-color" content="#ffffff"><title>{title} — Flaxon Docs</title>
<link rel="icon" href="{r("assets/images/logo/flaxon.png")}">
<link rel="stylesheet" href="{r("assets/css/style.css")}"><link rel="stylesheet" href="{r("assets/css/docs.css")}">
<script src="{r("assets/js/dark-mode.js")}"></script>
<script defer src="{r("assets/js/site-shell.js")}"></script>
<script defer src="{r("assets/js/docs.js")}"></script>
</head><body class="docs-page">
<a class="skip-link" href="#doc-main">Skip to content</a><div id="header"></div>
<div class="docs-layout"><div id="docs-sidebar"></div><main id="doc-main" tabindex="-1">
<nav class="doc-breadcrumb" aria-label="Breadcrumb"><a href="{r("docs.html")}">Documentation</a><span aria-hidden="true"> / </span>{crumb}<span>{title}</span></nav>
{actions}
<article class="doc-content">{source_note}{body}</article>
{after}
</main></div><div id="footer"></div></body></html>\n'''
    return re.sub(r"(?m)^[ \t]+$", "", output)


def write_llms(pages, grouped):
    """Publish /llms.txt (page index) and /llms-full.txt (core docs in one file)."""
    lines = [
        "# Flaxon",
        "",
        f"> Flaxon {VERSION}: Python APIs, Teloce interfaces and a production admin in one framework.",
        "",
        f"Full text of the core documentation: {SITE}/llms-full.txt",
    ]
    for name, entries in grouped.items():
        if entries:
            lines += ["", f"## {name}", ""]
            lines += [f"- [{e['title']}]({SITE}/{quote(e['url'], safe='/')})" for e in entries]
    (ROOT / "llms.txt").write_text("\n".join(lines) + "\n")
    full = (CONTENT / "llms-full.txt").read_text()
    if VERSION not in full[:2000]:
        raise ValueError(f"llms-full.txt is not for Flaxon {VERSION}; regenerate it in the framework")
    (ROOT / "llms-full.txt").write_text(full)


def build():
    manifest = json.loads((CONTENT / "manifest.json").read_text())
    pages = manifest["pages"]
    for entry in pages:
        override = ROOT / "content/overrides" / entry["source"]
        if override.exists():
            heading = re.search(r"^#\s+(.+)$", override.read_text(), re.M)
            if heading:
                entry["title"] = heading.group(1).strip()
    # A merged source is published inside its target page, so it shares that address.
    by_source = {e["source"]: e for e in pages}
    for old, new in MERGED.items():
        if by_source[old]["url"] != by_source[new]["url"]:
            (ROOT / by_source[old]["url"]).unlink(missing_ok=True)
            (ROOT / markdown_url(by_source[old]["url"])).unlink(missing_ok=True)
            by_source[old]["url"] = by_source[new]["url"]
    (CONTENT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    mapping = {e["source"]: e["url"] for e in pages}
    pages = [e for e in pages if e["source"] not in MERGED]
    imported = {e["url"] for e in pages}
    build_game_guide(ROOT)
    tutorial_url = "docs/fullstack/11-guessing-game.html"
    tutorial_text = (ROOT / "content/tutorials/guessing-game.md").read_text()
    tutorial_body = markdown.markdown(tutorial_text, extensions=["tables", "fenced_code", "toc"])
    preserved = [{"url": tutorial_url, "title": "Full-stack capstone: a guessing-game SPA", "section": "Full-stack course", "body": tutorial_body}]
    api_lesson_url = "docs/fullstack/12-teloce-flaxon-apis.html"
    api_lesson_body = markdown.markdown((ROOT / "content/tutorials/teloce-flaxon-apis.md").read_text(), extensions=["tables", "fenced_code", "toc"])
    preserved.append({"url": api_lesson_url, "title": "Lesson 12: Using Teloce and Flaxon APIs", "section": "Full-stack course", "body": api_lesson_body})
    routing_url = "docs/fullstack/13-html-spa-routing.html"
    routing_body = markdown.markdown((ROOT / "content/tutorials/html-spa-routing.md").read_text(), extensions=["tables", "fenced_code", "toc"])
    preserved.append({"url": routing_url, "title": "Lesson 13: Complete SPA routing with Flaxon and Teloce .html", "section": "Full-stack course", "body": routing_body})
    upgrade_url = "docs/guides/latest-upgrade.html"
    upgrade_body = markdown.markdown((ROOT / "content/tutorials/latest-upgrade.md").read_text(), extensions=["tables", "fenced_code", "toc"])
    preserved.append({"url": upgrade_url, "title": "Upgrade to the latest Flaxon workflow", "section": "Getting started", "body": upgrade_body})
    reference_url = "docs/guides/teloce-ssr-reference.html"
    reference_body = markdown.markdown((ROOT / "content/tutorials/teloce-ssr-reference.md").read_text(), extensions=["tables", "fenced_code", "toc"])
    preserved.append({"url": reference_url, "title": "Teloce SSR and hydration reference", "section": "Feature guides", "body": reference_body})
    downloads = ROOT / "downloads"
    downloads.mkdir(exist_ok=True)
    with zipfile.ZipFile(downloads / "flaxon-guessing-game.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for source in sorted((ROOT / "examples/guessing-game").rglob("*")):
            if source.is_file() and not any(part in {"__pycache__", ".pytest_cache", "data", ".venv", ".flaxon", "backups"} for part in source.parts):
                entry = zipfile.ZipInfo(source.relative_to(ROOT / "examples/guessing-game").as_posix(), date_time=(2000, 1, 1, 0, 0, 0))
                entry.compress_type = zipfile.ZIP_DEFLATED
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, source.read_bytes())
    for file in sorted((ROOT / "docs").rglob("*.html")):
        url = file.relative_to(ROOT).as_posix()
        if url in imported or url in {tutorial_url, api_lesson_url, routing_url, upgrade_url, reference_url}:
            continue
        soup = BeautifulSoup(file.read_text(), "html.parser")
        content = soup.select_one(".doc-content")
        if not content:
            continue
        for node in content.select(".doc-source, .doc-toc, .copy-btn"):
            node.decompose()
        heading = content.find("h1")
        title = (
            heading.get_text(" ", strip=True)
            if heading
            else file.stem.replace("-", " ").title()
        )
        preserved.append(
            {
                "url": url,
                "title": title,
                "section": "Website guides",
                "body": "".join(str(n) for n in content.contents),
            }
        )
    preserved = [e for e in preserved if not e["url"].startswith("docs/learn/")] + learn_pages()
    groups = navigation(pages + preserved)
    tutorials = {tutorial_url: "guessing-game", api_lesson_url: "teloce-flaxon-apis", routing_url: "html-spa-routing", upgrade_url: "latest-upgrade", reference_url: "teloce-ssr-reference"}
    for entry in preserved:
        if entry["url"] in tutorials:
            suffix = ".template.md" if entry["url"] == tutorial_url else ".md"
            entry["edit"] = f"content/tutorials/{tutorials[entry['url']]}{suffix}"

    for entry in pages:
        override = ROOT / "content/overrides" / entry["source"]
        text = (override if override.exists() else CONTENT / entry["source"]).read_text()
        for old, new in MERGED.items():
            if new == entry["source"]:
                extra = ROOT / "content/overrides" / old
                text += "\n\n" + demote_headings((extra if extra.exists() else CONTENT / old).read_text())
        text = re.sub(
            r"^:::\s+(\S+)\s*$(?:\n[ \t]+[^\n]*)*",
            lambda m: manifest["api_symbols"][m.group(1)],
            text,
            flags=re.M,
        )
        body = markdown.markdown(
            text,
            extensions=[
                "tables",
                "toc",
                "admonition",
                "attr_list",
                "def_list",
                "footnotes",
                "md_in_html",
                "pymdownx.superfences",
                "pymdownx.details",
                "pymdownx.tabbed",
                "pymdownx.tasklist",
            ],
            extension_configs={"pymdownx.tabbed": {"alternate_style": True}},
        )
        soup = BeautifulSoup(body, "html.parser")
        rewrite_links(soup, entry, mapping, manifest)
        for link in soup.select('a[href="https://github.com/aldanedev-create/teloce-py/blob/main/docs/ssr-and-hydration.md"]'):
            link["href"] = relative("docs/guides/teloce-ssr-reference.html", entry["url"])
        if entry["source"] in {"docs/guides/teloce-ssr-debugging.md", "examples/teloce_ssr/README.md"}:
            notice = soup.new_tag("p", attrs={"class": "doc-preview-note"})
            notice.append(f"Available in Flaxon {VERSION} with Teloce-Py {VERSION}. ")
            link = soup.new_tag("a", href=relative("docs/guides/latest-upgrade.html", entry["url"]) + "#teloce-ssr-hydration-and-browser-debugging")
            link.string = "Install the published packages"
            notice.append(link)
            soup.insert(0, notice)

        # One page heading; subsequent source headings retain their original IDs.
        if not soup.find("h1"):
            heading = soup.new_tag("h1")
            heading.string = entry["title"]
            soup.insert(0, heading)
        for heading in soup.find_all("h1")[1:]:
            heading.name = "h2"
        output = ROOT / entry["url"]
        output.parent.mkdir(parents=True, exist_ok=True)
        if entry["url"] in {"docs/fullstack/index.html", "docs/fullstack/10-production.html"}:
            usage_note = soup.new_tag("p")
            usage_note.string = "Flaxon full-stack examples use .html Teloce single-file components. app.use_teloce() compiles them; request.compile() serves their browser application shell. See lesson 13 for the complete data-teloce-link routing workflow."
            soup.append(usage_note)
            capstone = soup.new_tag("p")
            link = soup.new_tag("a", href="11-guessing-game.html")
            link.string = "Next: build the complete guessing-game SPA with Admin and Render deployment"
            capstone.append(link)
            soup.append(capstone)
            api_link = soup.new_tag("a", href="12-teloce-flaxon-apis.html")
            api_link.string = "Lesson 12: using Teloce and Flaxon APIs"
            api_paragraph = soup.new_tag("p")
            api_paragraph.append(api_link)
            soup.append(api_paragraph)
        output.write_text(page_shell(entry, str(soup), manifest, groups))
    for entry in preserved:
        (ROOT / entry["url"]).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / entry["url"]).write_text(page_shell(entry, entry["body"], groups=groups))
    all_pages = pages + [{k: v for k, v in e.items() if k not in ("body", "edit")} for e in preserved]
    for entry in all_pages:
        write_markdown(entry)
    # Root entry points keep working and carry the same readable layout.
    for alias, canonical in [
        ("installation.html", "docs/getting-started/installation.html"),
        ("security.html", "docs/security.html"),
    ]:
        entry = next(e for e in pages if e["url"] == canonical)
        soup = BeautifulSoup((ROOT / canonical).read_text(), "html.parser")
        content = soup.select_one(".doc-content")
        content.select_one(".doc-source").decompose()
        for node in content.select("[href], [src]"):
            attr = "href" if node.has_attr("href") else "src"
            value = node[attr]
            if not urlsplit(value).scheme and not value.startswith("#"):
                node[attr] = posixpath.normpath(
                    posixpath.join(posixpath.dirname(canonical), value)
                )
        (ROOT / alias).write_text(
            page_shell(
                {**entry, "url": alias}, "".join(str(n) for n in content.contents)
            )
        )
    grouped = navigation(all_pages)
    by_url = {e["url"]: e for e in all_pages}
    nav = '<nav id="docs-navigation" aria-label="Flaxon documentation"><label for="docs-nav-filter">Find a page</label><input id="docs-nav-filter" type="search" placeholder="Filter navigation…" autocomplete="off"><a href="/docs.html" class="docs-home">Documentation home</a>'
    popular = "".join(f'<li><a href="{url}">{html.escape(by_url[url]["title"])}</a></li>' for url in POPULAR if url in by_url)
    catalog = (
        "<h1>Flaxon documentation</h1><p>Build complete applications with Python: APIs, pages, a database, Admin and CMS.</p>"
        '<div class="doc-paths"><a href="docs/learn/index.html"><strong>New here? Start the course</strong><span>Full-stack or backend only, one short lesson at a time.</span></a>'
        '<a href="docs/getting-started/quickstart.html"><strong>Quickstart</strong><span>Install Flaxon and run your first app.</span></a>'
        '<a href="ai.html"><strong>Use Flaxon with AI</strong><span>Give your AI tool the current documentation.</span></a>'
        '<a href="api.html"><strong>API reference</strong><span>Exact names and signatures.</span></a></div>'
        f"<h2>Popular pages</h2><ul>{popular}</ul><h2>All documentation</h2>"
    )
    for name, entries in grouped.items():
        if not entries:
            continue
        nav += f'<details class="docs-nav-group"><summary>{html.escape(name)}</summary><ul>'
        catalog += f"<details><summary>{html.escape(name)} ({len(entries)})</summary><ul>"
        for entry in entries:
            nav += f'<li><a href="/{entry["url"]}">{html.escape(entry["title"])}</a></li>'
            catalog += f'<li><a href="{entry["url"]}">{html.escape(entry["title"])}</a></li>'
        nav += "</ul></details>"
        catalog += "</ul></details>"
    nav += '<p id="docs-nav-empty" hidden>No matching pages.</p></nav>'
    sidebar = f'<aside class="doc-sidebar"><button id="docs-menu-toggle" class="docs-menu-toggle" type="button" aria-expanded="false" aria-controls="docs-navigation">Documentation navigation <span aria-hidden="true">▾</span></button>{nav}</aside>\n'
    (ROOT / "components/sidebar.html").write_text(sidebar)
    (ROOT / "docs.html").write_text(
        page_shell({"url": "docs.html", "title": "Documentation"}, catalog)
    )
    api_items = "".join(f'<li><a href="{e["url"]}">{html.escape(e["title"])}</a></li>' for e in grouped["API Reference"])
    (ROOT / "api.html").write_text(page_shell({"url": "api.html", "title": "API reference"}, f"<h1>API reference</h1><p>Generated from the framework source for Flaxon {VERSION}.</p><ul>{api_items}</ul>"))
    ai_body = markdown.markdown((ROOT / "content/tutorials/use-flaxon-with-ai.md").read_text(), extensions=["tables", "fenced_code", "toc"])
    (ROOT / "ai.html").write_text(page_shell({"url": "ai.html", "title": "Use Flaxon with AI"}, ai_body))
    header = ROOT / "components/header.html"
    header.write_text(re.sub(r'(class="site-version"[^>]*>)v[\d.]+<', rf"\g<1>v{VERSION}<", header.read_text()))
    search = []
    light = []
    for entry in all_pages:
        soup = BeautifulSoup((ROOT / entry["url"]).read_text(), "html.parser")
        article = soup.select_one(".doc-content")
        search.append(
            {
                "title": entry["title"],
                "url": "/" + entry["url"],
                "section": entry["section"],
                "content": article.get_text(" ", strip=True),
            }
        )
        group = nav_group(entry["url"])
        light.append(
            {
                "title": entry["title"],
                "url": "/" + entry["url"],
                "section": group,
                "area": "Learn" if group == "Learn" else "API" if group == "API Reference" else "Docs",
                "headings": [h.get_text(" ", strip=True) for h in article.select("h2, h3")],
                "excerpt": article.get_text(" ", strip=True)[:160],
            }
        )
    (ROOT / "data/search-lite.json").write_text(json.dumps({"pages": light}, ensure_ascii=False, separators=(",", ":")) + "\n")
    (ROOT / "data/search-index.json").write_text(
        json.dumps({"pages": search}, indent=2, ensure_ascii=False) + "\n"
    )
    (ROOT / "data/docs-manifest.json").write_text(
        json.dumps(
            {
                "repository": manifest["repository"],
                "commit": manifest["commit"],
                "pages": all_pages,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n"
    )
    # Retain existing public URLs and add every indexed document.
    namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", namespace)
    sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
    for node in list(sitemap):
        loc = node.find(f"{{{namespace}}}loc")
        if loc is not None and loc.text:
            loc.text = loc.text.replace("https://flaxon.dev", SITE)
        location = node.findtext(f"{{{namespace}}}loc") or ""
        target = ROOT / (unquote(urlsplit(location).path).lstrip("/") or "index.html")
        if target.is_dir():
            target = target / "index.html"
        if not target.is_file():
            sitemap.remove(node)
    existing = {node.findtext(f"{{{namespace}}}loc"): node for node in sitemap}
    for entry in all_pages:
        location = f"{SITE}/" + quote(entry["url"], safe="/")
        node = existing.get(location)
        if node is None:
            node = ET.SubElement(sitemap, f"{{{namespace}}}url")
            ET.SubElement(node, f"{{{namespace}}}loc").text = location
        lastmod = node.find(f"{{{namespace}}}lastmod")
        if lastmod is None:
            lastmod = ET.SubElement(node, f"{{{namespace}}}lastmod")
        lastmod.text = manifest.get("lastmod", "2026-10-09")
    ET.indent(sitemap, space="  ")
    ET.ElementTree(sitemap).write(ROOT / "sitemap.xml", encoding="utf-8", xml_declaration=True)

    write_llms(all_pages, grouped)
    build_ask(all_pages)

    print(
        f"Built {len(pages)} framework pages, retained {len(preserved)} website guides, indexed {len(search)} docs pages"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--revision", help="Published commit matching the source checkout")
    args = parser.parse_args()
    if args.source:
        sync(args.source, revision=args.revision)
    build()
