"""Content coverage and link invariants for the generated documentation."""

import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((ROOT / "data/docs-manifest.json").read_text())
        cls.source = json.loads((ROOT / "content/framework/manifest.json").read_text())
        cls.search = json.loads((ROOT / "data/search-index.json").read_text())["pages"]
        cls.html = {
            p: BeautifulSoup(p.read_text(), "html.parser") for p in ROOT.rglob("*.html") if "templates" not in p.relative_to(ROOT).parts and not p.is_relative_to(ROOT / "examples/guessing-game")
        }

    def test_ssr_release_is_discoverable_and_installation_is_coordinated(self):
        expected = {"/docs/guides/teloce-ssr-debugging.html", "/docs/guides/teloce-ssr-reference.html", "/docs/projects/teloce-ssr/index.html"}
        self.assertTrue(expected.issubset({entry["url"] for entry in self.search}))
        guide = self.html[ROOT / "docs/guides/teloce-ssr-debugging.html"]
        self.assertIn("Available in Flaxon 0.4.0", guide.get_text(" ", strip=True))
        self.assertIn("teloce-ssr-reference.html", {a["href"] for a in guide.select("a[href]")})
        install = self.html[ROOT / "docs/guides/latest-upgrade.html"].get_text(" ", strip=True)
        for commit in ("flaxon[standard,admin]==0.4.0", "teloce-py==0.4.0"):
            self.assertIn(commit, install)
        for page in ("12-teloce-flaxon-apis", "13-html-spa-routing"):
            links = {a["href"] for a in self.html[ROOT / f"docs/fullstack/{page}.html"].select("a[href]")}
            self.assertIn("../guides/teloce-ssr-debugging.html", links)

    def test_release_examples_and_course_overrides(self):
        import zipfile
        requirements = (ROOT / "examples/guessing-game/requirements.txt").read_text()
        self.assertIn("flaxon[standard,admin]==0.4.0", requirements)
        self.assertIn("teloce-py==0.4.0", requirements)
        self.assertNotIn("git+", requirements)
        with zipfile.ZipFile(ROOT / "downloads/flaxon-guessing-game.zip") as archive:
            for path in ("requirements.txt", "management.py", "modules/game/ui/client.ts"):
                self.assertEqual(archive.read(path), (ROOT / "examples/guessing-game" / path).read_bytes())
        for number in range(1, 17):
            page = self.html[ROOT / f"docs/fullstack/project-manager/{number:02d}.html"]
            self.assertNotIn("3.0.0", page.get_text())
        checking = self.html[ROOT / "docs/fullstack/project-manager/14.html"].get_text()
        self.assertIn("not yet type-clean", checking)
        guide = self.html[ROOT / "docs/guides/typecheck.html"].get_text()
        self.assertIn("tsconfig.json", guide)
        self.assertIn("typecheck=False", guide)

    def test_recording_course_and_admin_password_guidance(self):
        for number in range(1, 17):
            page = self.html[ROOT / f"docs/fullstack/project-manager/{number:02d}.html"]
            self.assertIn("What to say", page.get_text(" ", strip=True))
        edit = self.html[ROOT / "docs/fullstack/project-manager/05.html"].get_text(" ", strip=True)
        self.assertIn("find this exact block", edit)
        orm = self.html[ROOT / "docs/fullstack/project-manager/03.html"].get_text(" ", strip=True)
        self.assertIn("from flaxon.db import in_transaction", orm)
        admin = self.html[ROOT / "docs/guides/admin-cms.html"].get_text(" ", strip=True)
        self.assertIn("still creates the account", admin)
        self.assertNotIn('"password": "change-me"', admin)
        release = self.html[ROOT / "docs/fullstack/project-manager/01.html"].get_text(" ", strip=True)
        self.assertIn("published Flaxon 0.4.0", release)

    def test_pwa_course_and_plugin_guide_are_discoverable(self):
        urls = {entry["url"] for entry in self.search}
        self.assertIn("/docs/fullstack/project-manager/16.html", urls)
        self.assertIn("/docs/guides/teloce-first-party-plugins.html", urls)
        lesson = self.html[ROOT / "docs/fullstack/project-manager/16.html"].get_text(" ", strip=True)
        for text in ("scripts/create_pwa_icons.py", "PwaStatus.html", "scripts/pwa_smoke.py", "does not save tasks offline"):
            self.assertIn(text, lesson)
        pdf = ROOT / "downloads/flaxon-project-manager-course.pdf"
        self.assertTrue(pdf.read_bytes().startswith(b"%PDF-"))

    def test_all_synced_markdown_has_a_published_page(self):
        for entry in self.source["pages"]:
            with self.subTest(source=entry["source"]):
                self.assertTrue(
                    (ROOT / "content/framework" / entry["source"]).is_file()
                )
                self.assertTrue((ROOT / entry["url"]).is_file())
                self.assertEqual(
                    len(self.html[ROOT / entry["url"]].select(".doc-content h1")), 1
                )

    def test_search_covers_every_document_and_navigation_link(self):
        expected = {"/" + e["url"] for e in self.manifest["pages"]}
        self.assertEqual({e["url"] for e in self.search}, expected)
        nav = self.html[ROOT / "components/sidebar.html"]
        self.assertTrue(expected.issubset({a["href"] for a in nav.select("a[href]")}))
        self.assertEqual(len(expected), len(self.manifest["pages"]))

    def test_core_concepts_are_discoverable_without_removing_old_urls(self):
        core = {e.get("source") for e in self.source["pages"] if e["section"] == "Core concepts"}
        for name in ("routing", "requests", "responses", "middleware", "validation",
                     "authentication", "authorization", "databases", "Modules",
                     "jinax", "websockets", "tasks", "testing"):
            self.assertIn(f"docs/guides/{name}.md", core)
        self.assertIn("docs/architecture.md", core)
        self.assertIn("docs/configuration.md", core)

    def test_examples_keep_fullstack_and_backend_paths(self):
        page = self.html[ROOT / "examples.html"]
        text = page.get_text(" ", strip=True)
        for label in ("Teloce", "Jinax", "Backend-only", "Browser demos"):
            self.assertIn(label, text)
        links = {a["href"] for a in page.select("a[href]")}
        for url in ("docs/examples/basic-api.html", "docs/examples/react-backend.html",
                    "docs/examples/android-backend.html", "docs/examples/websocket-chat.html",
                    "docs/examples/jinax-website.html", "docs/examples/large-application.html",
                    "docs/guides/backend-only.html", "docs/projects/teloce-taskboard/index.html"):
            self.assertIn(url, links)

    def test_fullstack_course_has_all_ten_lessons(self):
        paths = [
            e["url"]
            for e in self.manifest["pages"]
            if e["section"] == "Full-stack course"
        ]
        self.assertEqual(len(paths), 31)
        for number in range(1, 17):
            self.assertIn(f"docs/fullstack/project-manager/{number:02d}.html", paths)
        self.assertIn("docs/fullstack/11-guessing-game.html", paths)
        for number in range(1, 11):
            self.assertTrue(any(f"/fullstack/{number:02d}-" in p for p in paths))

    def test_local_links_assets_and_fragment_targets_exist(self):
        for file, soup in self.html.items():
            for node in soup.select("[href], [src]"):
                attr = "href" if node.has_attr("href") else "src"
                value = node[attr]
                url = urlsplit(value)
                if url.scheme or url.netloc:
                    continue
                if not url.path and (
                    not url.fragment or file.parent.name in ("components", "partials")
                ):
                    continue
                target = (
                    (
                        ROOT / url.path.lstrip("/")
                        if url.path.startswith("/")
                        else file.parent / unquote(url.path)
                    ).resolve()
                    if url.path
                    else file
                )
                if target.is_dir():
                    target = target / "index.html"
                with self.subTest(file=file.relative_to(ROOT), link=value):
                    self.assertTrue(target.exists())
                    if url.fragment and target.suffix == ".html":
                        self.assertIn(
                            unquote(url.fragment),
                            {n["id"] for n in self.html[target].select("[id]")},
                        )

    def test_all_docs_have_the_same_layout_and_accessible_controls(self):
        for entry in self.manifest["pages"]:
            soup = self.html[ROOT / entry["url"]]
            with self.subTest(page=entry["url"]):
                self.assertIsNotNone(soup.select_one(".docs-layout #docs-sidebar"))
                self.assertIsNotNone(soup.select_one("main#doc-main"))
                self.assertIsNotNone(soup.select_one(".skip-link"))
                self.assertTrue(
                    any(
                        "dark-mode.js" in s.get("src", "")
                        for s in soup.select("script")
                    )
                )
                self.assertFalse(
                    any("alpinejs" in s.get("src", "") for s in soup.select("script"))
                )

    def test_sitemap_covers_all_indexed_docs(self):
        sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
        urls = {node.text for node in sitemap.findall("{*}url/{*}loc")}
        for entry in self.manifest["pages"]:
            self.assertIn("https://flaxon-website.vercel.app/" + entry["url"], urls)
        for url in urls:
            target = ROOT / (unquote(urlsplit(url).path).lstrip("/") or "index.html")
            if target.is_dir():
                target = target / "index.html"
            self.assertTrue(target.is_file(), url)

    def test_latest_release_guidance_is_indexed_and_versions_are_clear(self):
        urls = {entry["url"] for entry in self.manifest["pages"]}
        for path in ("docs/guides/json-serialization.html", "docs/guides/request-security-upgrade.html",
                     "docs/releases/readiness-audit.html", "docs/guides/latest-upgrade.html"):
            self.assertIn(path, urls)
        guide = self.html[ROOT / "docs/guides/latest-upgrade.html"].get_text(" ", strip=True)
        for expected in ("JSON_SERIALIZER", "LegacyJSONResponse", "management.py", "Argon2id", "third of six"):
            self.assertIn(expected, guide)
        for entry in self.source["pages"]:
            notices = self.html[ROOT / entry["url"]].select(".doc-version-note")
            self.assertEqual(len(notices), 1)
            self.assertIn("0.4.0 are available on PyPI", notices[0].get_text())

    def test_api_directives_are_rendered_from_real_source(self):
        self.assertTrue(self.source["api_symbols"])
        for name, fragment in self.source["api_symbols"].items():
            with self.subTest(symbol=name):
                self.assertNotIn("not exported", fragment)
                self.assertIn("View implementation", fragment)

    def test_ai_files_are_current_and_link_to_real_pages(self):
        index = (ROOT / "llms.txt").read_text()
        self.assertIn("Flaxon 0.4.0", index)
        self.assertIn("0.4.0", (ROOT / "llms-full.txt").read_text()[:2000])
        links = [line.split("](")[1].rstrip(")") for line in index.splitlines() if line.startswith("- [")]
        self.assertTrue(links)
        for link in links:
            self.assertTrue((ROOT / unquote(urlsplit(link).path).lstrip("/")).is_file(), link)

    def test_home_page_shows_content_without_waiting(self):
        home = (ROOT / "index.html").read_text()
        for slow in ("loading-overlay", "cdn.tailwindcss.com", "alpinejs", "highlight.min.js"):
            self.assertNotIn(slow, home)
        self.assertIn("Simple Python.", home)


if __name__ == "__main__":
    unittest.main()
