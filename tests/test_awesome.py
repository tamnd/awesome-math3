"""Tests of the generator. The build tests need a handbook checkout (run `uv run tools/awesome.py sync` first, or set MATH3_HANDBOOK)."""

import importlib.util
import os
import re

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("awesome", os.path.join(ROOT, "tools", "awesome.py"))
aw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(aw)

HANDBOOK = os.environ.get("MATH3_HANDBOOK") or os.path.join(ROOT, ".cache", "handbook")
needs_handbook = pytest.mark.skipif(not os.path.exists(os.path.join(HANDBOOK, "roadmap.yaml")), reason="no handbook checkout")


def test_anchor_is_the_github_form():
    assert aw.anchor("Geometry and topology") == "geometry-and-topology"
    assert aw.anchor("1. Pure mathematics major") == "1-pure-mathematics-major"
    assert aw.anchor("Undergraduate (A)") == "undergraduate-a"


def test_detex_removes_math_from_labels():
    assert aw.detex(r"The group $\mathrm{GL}_n$") == "The group GL_n"
    assert aw.label("A [draft] note") == r"A \[draft\] note"


def test_authors_join_a_split_suffix():
    assert aw.authors_of({"authors": ["Hartley Rogers", "Jr."]}) == ["Hartley Rogers, Jr."]
    assert aw.authors_of({"authors": ["Lynn Arthur Steen", "J. Arthur Seebach", "Jr."]}) == ["Lynn Arthur Steen", "J. Arthur Seebach, Jr."]


def test_same_person():
    assert aw.same_person("Carl Friedrich Gauss", "Johann Carl Friedrich Gauss")
    assert aw.same_person("P. Erdős", "Paul Erdős")
    assert not aw.same_person("Jacob Bernoulli", "Johann Bernoulli")
    assert not aw.same_person("Euler", "Leonhard Euler")


def test_work_link_prefers_the_free_url():
    r = {"url": "https://example.org/book.pdf", "doi": "10.1000/x", "open": True}
    assert aw.work_link(r) == ("https://example.org/book.pdf", "https://doi.org/10.1000/x")
    r["open"] = False
    assert aw.work_link(r) == ("https://doi.org/10.1000/x", "")
    assert aw.work_link({"arxiv": "2101.00001"}) == ("https://arxiv.org/abs/2101.00001", "")
    assert aw.work_link({}) == ("", "")


def test_join_names():
    assert aw.join_names(["A"]) == "A"
    assert aw.join_names(["A", "B"]) == "A and B"
    assert aw.join_names(["A", "B", "C"]) == "A, B and others"
    assert aw.join_names(["A", "B", "C"], short=False) == "A, B and C"
    assert aw.join_names(["A", "B"], lang="vi") == "A và B"
    assert aw.join_names(["A", "B", "C"], lang="vi") == "A, B và cs."


def test_the_string_tables_have_the_same_keys():
    for lang in aw.LANGS:
        assert set(aw.STRINGS[lang]) == set(aw.STRINGS["en"]), lang
        for k, v in aw.STRINGS["en"].items():
            if isinstance(v, dict) and k != "shelf":
                assert set(aw.STRINGS[lang][k]) == set(v), (lang, k)
        for k, text in aw.flat_strings(aw.STRINGS[lang]):
            assert "\u2013" not in text and "\u2014" not in text, (lang, k)


def test_vietnamese_anchors_keep_the_letters():
    assert aw.anchor("Hình học và tôpô") == "hình-học-và-tôpô"
    assert aw.anchor("Trung học cơ sở (S)") == "trung-học-cơ-sở-s"


@needs_handbook
def test_build_is_deterministic_and_links_resolve():
    _, _, _, first = aw.generate(HANDBOOK)
    _, _, _, second = aw.generate(HANDBOOK)
    assert first == second
    assert aw.check_internal_links(first) == []
    assert "README.md" in first
    assert sum(1 for p in first if p.startswith("volumes/")) == 302


@needs_handbook
def test_vietnamese_build_is_deterministic_and_links_resolve():
    _, _, m, files = aw.generate(HANDBOOK)
    first = aw.Pages(m, "vi").build()
    second = aw.Pages(m, "vi").build()
    assert first == second
    assert all(p.startswith("vi/") for p in first)
    assert aw.check_pages(files) == []
    # the same file names as the English pages
    english = {p for p in files if not p.startswith("vi/")}
    assert {p[len("vi/") :] for p in first} == english
    # each page links the same page in the other edition, in the line under its title
    for path in english:
        there = aw.BLOB + "vi/README.md" if path == "README.md" else os.path.relpath("vi/" + path, os.path.dirname(path))
        assert files[path].split("\n")[2] == f"This page in Vietnamese: [Tiếng Việt]({there}).", path
        back = os.path.relpath(path, os.path.dirname("vi/" + path))
        assert first["vi/" + path].split("\n")[2] == f"Trang này bằng tiếng Anh: [English]({back}).", path


@needs_handbook
def test_the_vietnamese_pdf_link_needs_the_asset_in_the_lock():
    _, _, m, _ = aw.generate(HANDBOOK)
    code = next(c for c in m.hb.order if f"{m.hb.written.get(c, {}).get('dir')}-vi.pdf" in m.assets)
    d = m.hb.written[code]["dir"]
    page = f"vi/volumes/{aw.vol_file(m, code)}"
    url = f"{aw.RELEASE_DOWNLOAD}/{d}-vi.pdf"
    assert url in aw.Pages(m, "vi").build()[page]
    m.assets = set(m.assets) - {f"{d}-vi.pdf"}
    files = aw.Pages(m, "vi").build()
    assert url not in files[page]
    assert url not in files["vi/README.md"]
    # every link to a release file in the pages is in the lock
    for lang in aw.LANGS:
        for path, text in aw.Pages(m, lang).build().items():
            for name in re.findall(re.escape(aw.RELEASE_DOWNLOAD) + r"/([^)\s]+)\)", text):
                assert name in m.assets, (path, name)


@needs_handbook
def test_the_vietnamese_pages_use_the_translated_titles_and_terms():
    _, _, m, files = aw.generate(HANDBOOK)
    code = next(c for c in m.hb.order if m.hb.translated["vi"].get(c, {}).get("title"))
    page = files[f"vi/volumes/{aw.vol_file(m, code)}"]
    assert page.startswith(f"# {code} {m.hb.translated['vi'][code]['title']}\n")
    assert f"{aw.SITE}/vi/read/{code.lower()}/" in page
    terms = [t for t in m.hb.terms["vi"].values() if t]
    assert terms and any(t in page for t in terms)


@needs_handbook
def test_generated_text_has_no_dashes():
    _, _, _, files = aw.generate(HANDBOOK)
    for path, text in files.items():
        assert "\u2014" not in text, path


@needs_handbook
def test_aliases_join_the_names_of_one_person():
    _, _, m, _ = aw.generate(HANDBOOK)
    assert m.pid("P. Erdős") == m.pid("Paul Erdős")
    assert m.person_name[m.pid("P. Erdős")] == "Paul Erdős"
    # two different people with the same family name stay apart
    assert m.pid("Klaus Wagner") != m.pid("Klaus W. Wagner")
    assert m.is_org(m.pid("OpenAI"))
    assert not m.is_org(m.pid("Paul Erdős"))


def test_link_report_lists_dead_and_blocked_links(tmp_path):
    path = tmp_path / "report.md"
    now = aw.dt.datetime(2026, 12, 27, tzinfo=aw.dt.UTC)
    dead = ["data/resources.yaml:x: https://example.org/a (404)"]
    soft = ["data/resources.yaml:y: https://example.org/b (403)"]
    aw.write_link_report(str(path), now, 10, dead, soft)
    text = path.read_text()
    assert "opened 10 links. 1 link did not open, and 1 site refused" in text
    assert "- [ ] `data/resources.yaml:x`: https://example.org/a (404) [archive](https://web.archive.org/web/https://example.org/a)" in text
    assert "- `data/resources.yaml:y`: https://example.org/b (403)" in text
    assert "\u2014" not in text


def test_a_curated_key_that_the_handbook_cites_keeps_its_curated_volumes():
    _, _, m, files = aw.generate(HANDBOOK)
    key = "williams2014"
    assert key in m.hb.refs and key not in m.extra_keys
    assert {"D14", "D24"} <= set(m.work_volumes[key])
    planned = next(v for k, v in files.items() if k.startswith("volumes/D24-"))
    assert m.works[key]["title"].split(":")[0] in planned
    written = next(v for k, v in files.items() if k.startswith("volumes/D14-"))
    more = written.split("## More works")[1].split("\n## ")[0] if "## More works" in written else ""
    assert key not in more and m.works[key]["title"].split(":")[0] not in more
