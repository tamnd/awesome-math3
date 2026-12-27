"""Tests of the generator. The build tests need a handbook checkout (run `uv run tools/awesome.py sync` first, or set MATH3_HANDBOOK)."""

import importlib.util
import os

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


@needs_handbook
def test_build_is_deterministic_and_links_resolve():
    _, _, _, first = aw.generate(HANDBOOK)
    _, _, _, second = aw.generate(HANDBOOK)
    assert first == second
    assert aw.check_internal_links(first) == []
    assert "README.md" in first
    assert sum(1 for p in first if p.startswith("volumes/")) == 302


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
