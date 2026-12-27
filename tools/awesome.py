#!/usr/bin/env python3
"""Build and check awesome-math3 from the data of math3-handbook.

Usage:
  uv run tools/awesome.py build [--handbook DIR] [--check]
  uv run tools/awesome.py check [--handbook DIR]
  uv run tools/awesome.py stats [--handbook DIR]
  uv run tools/awesome.py links [--all] [--handbook DIR]
  uv run tools/awesome.py sync [--ref main]

The spec of the list is in the notes of the project (Spec/2148-math/awesome).
"""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
CACHE = os.path.join(ROOT, ".cache")
HANDBOOK_REPO = "tamnd/math3-handbook"
SITE = "https://math3.tamnd.com"
RELEASE_DOWNLOAD = f"https://github.com/{HANDBOOK_REPO}/releases/latest/download"
LIST_REPO = "https://github.com/tamnd/awesome-math3"
BLOB = f"{LIST_REPO}/blob/main/"
GENERATED_DIRS = ["shelves", "volumes", "topics"]
USER_AGENT = f"awesome-math3-linkcheck/1.0 (+{LIST_REPO})"
SPARSE = ["/roadmap.yaml", "/docs/plan/roadmap/", "/content/*/volume.yaml", "/content/*/*/chapter.yaml", "/refs/", "/concepts/", "/style/banned.yaml"]

READ_NOTE = {
    "Read online": "The handbook volume on the website, chapter by chapter.",
    "PDF": "The handbook volume as one PDF, from the latest release.",
    "EPUB": "The handbook volume as an e-book, from the latest release.",
    "PDF in Vietnamese": "The Vietnamese edition as one PDF.",
    "EPUB in Vietnamese": "The Vietnamese edition as an e-book.",
}
LEVEL_NAMES = {
    "elementary": "Elementary school",
    "middle": "Middle school",
    "high": "High school",
    "undergraduate": "Undergraduate",
    "graduate": "Graduate",
    "research": "Research",
}
STATUS_NAMES = {"released": "released", "writing": "being written", "planned": "planned"}

KIND = {
    "book": "book",
    "article": "article",
    "inproceedings": "paper",
    "incollection": "chapter",
    "chapter": "chapter",
    "report": "report",
    "preprint": "preprint",
    "thesis": "thesis",
    "notes": "lecture notes",
    "web": "web page",
    "software": "software",
}
KIND_GROUP = {
    "book": 0,
    "article": 1,
    "inproceedings": 1,
    "incollection": 1,
    "chapter": 1,
    "report": 2,
    "preprint": 2,
    "thesis": 2,
    "notes": 3,
    "web": 3,
    "software": 3,
}
GROUP_TITLES = ["Books", "Articles and chapters", "Reports, preprints and theses", "Notes, web pages and software"]

COURSE_MATERIALS = {"video", "notes", "problems", "solutions", "exams", "book", "code"}
RESOURCE_GROUPS = [
    ("search", "Search the literature"),
    ("reference", "Reference works and databases"),
    ("questions", "Ask questions"),
    ("history", "History"),
    ("formal", "Formal mathematics"),
    ("software", "Software"),
    ("texts", "Open textbooks"),
    ("courses", "Open courses"),
]
PERSON_LINK_ORDER = ["homepage", "mactutor", "institution", "wikipedia", "blog", "genealogy", "orcid"]

# ---------------------------------------------------------------- utilities


def die(msg: str) -> None:
    print(f"awesome: {msg}", file=sys.stderr)
    sys.exit(1)


def load_yaml(path: str):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def one_line(text) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()


def sentence(text) -> str:
    s = one_line(text)
    if s and s[-1] not in ".!?":
        s += "."
    return s


_TEX_CMD = re.compile(r"\\(?:mathrm|mathbb|mathbf|mathcal|mathfrak|mathsf|operatorname|text|textrm|textit|emph)\{([^{}]*)\}")


def detex(text: str) -> str:
    """Plain text for link labels: GitHub does not render math inside a link."""

    def repl(m):
        s = m.group(1)
        s = _TEX_CMD.sub(r"\1", s)
        s = re.sub(r"\\([A-Za-z]+)", r"\1", s)
        return s.replace("{", "").replace("}", "")

    return re.sub(r"\$([^$]*)\$", repl, text)


def label(text: str) -> str:
    s = detex(one_line(text))
    return s.replace("[", "\\[").replace("]", "\\]")


def anchor(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def join_names(names: list[str], short: bool = True) -> str:
    names = [n for n in names if n]
    if not names:
        return ""
    if short and len(names) >= 3:
        return f"{names[0]}, {names[1]} and others"
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]


def code_key(code: str):
    m = re.match(r"([A-Z]+)(\d+)$", code)
    return (m.group(1), int(m.group(2))) if m else (code, 0)


def plural(n: int, one: str, many: str | None = None) -> str:
    return f"{n} {one if n == 1 else (many or one + 's')}"


ORG_WORDS = re.compile(
    r"\b(Institute|Institution|Standards|Organization|Organisation|Olympiad|Committee|Society|Project|Group|Team|Collaboration|Association|University|Consortium|Task Force|Foundation|Council|Agency|Bureau|Office|Department|Commission|Board|Center|Centre|Inc|Ltd|Corporation|Community|Union|Academy|Laboratory|Programme|Program|Contributors|Developers|Authors)\b"
)
SUFFIXES = {"Jr.", "Jr", "Sr.", "Sr", "II", "III", "IV"}


def authors_of(r: dict) -> list[str]:
    """The authors of a record, with a suffix that YAML split off joined back."""
    out = []
    for a in r.get("authors") or []:
        a = one_line(a)
        if a in SUFFIXES and out:
            out[-1] = f"{out[-1]}, {a}"
        elif a:
            out.append(a)
    return out


def family(name: str) -> str:
    parts = [p for p in re.sub(r",.*$", "", name).split() if p not in SUFFIXES]
    return parts[-1].lower() if parts else ""


def same_person(author: str, subject: str) -> bool:
    """`Carl Friedrich Gauss` and `Johann Carl Friedrich Gauss`; `P. Erdős` and `Paul Erdős`."""
    a = [p for p in re.sub(r",.*$", "", author).split()[:-1]]
    t = re.sub(r",.*$", "", subject).split()[:-1]
    if not a:
        return False
    for p in a:
        if p.endswith(".") and len(p) <= 3:
            if not any(x.startswith(p[0]) for x in t):
                return False
        elif p not in t:
            return False
    return True


# ---------------------------------------------------------------- the handbook


class Handbook:
    def __init__(self, root: str):
        self.root = root
        if not os.path.exists(os.path.join(root, "roadmap.yaml")):
            die(f"no roadmap.yaml in {root}; run `sync` or give --handbook")
        rm = load_yaml(os.path.join(root, "roadmap.yaml"))
        self.shelves: dict[str, str] = rm["shelves"]
        self.levels: list[str] = rm["levels"]
        self.volumes: dict[str, dict] = {v["code"]: v for v in rm["volumes"]}
        self.order = [v["code"] for v in rm["volumes"]]
        self._load_shelf_files()
        self._load_paths()
        self._load_content()
        self._load_refs()
        self._load_concepts()
        self.banned = self._load_banned()

    # the plan prose of each volume, from the shelf files of the roadmap
    def _load_shelf_files(self):
        self.shelf_intro: dict[str, str] = {}
        self.plans: dict[str, dict[str, str]] = {}
        for letter in self.shelves:
            files = sorted(glob.glob(os.path.join(self.root, "docs/plan/roadmap", f"{letter}-*.md")))
            if not files:
                continue
            text = open(files[0], encoding="utf-8").read()
            paras = re.split(r"\n\s*\n", text)
            for p in paras[1:]:
                if p.strip() and not p.lstrip().startswith(("#", "|", "```")):
                    self.shelf_intro[letter] = one_line(p)
                    break
            for sec in re.split(r"\n### ", text)[1:]:
                m = re.match(r"([A-Z]+\d+) ", sec)
                if not m:
                    continue
                fields = {}
                for fm in re.finditer(r"\*\*([A-Za-z ]+)\.\*\*\s+(.*?)(?=\n\s*\n|\Z)", sec, re.S):
                    fields[fm.group(1).strip()] = one_line(fm.group(2))
                self.plans[m.group(1)] = fields

    def _load_paths(self):
        self.paths: list[dict] = []
        p = os.path.join(self.root, "docs/plan/roadmap/paths.md")
        if not os.path.exists(p):
            return
        text = open(p, encoding="utf-8").read()
        notes = {}
        notes_part = text.split("## Notes on the paths", 1)
        if len(notes_part) == 2:
            for m in re.finditer(r"^(\d+)\. \*\*(.+?)\*\* (.*)$", notes_part[1], re.M):
                notes[int(m.group(1))] = (m.group(2).rstrip("."), one_line(m.group(3)))
        for m in re.finditer(r"^\| (\d+) \| (.+?) \| (.+?) \| (.+?) \| (\d+) \| ([\d,]+) \|$", text, re.M):
            n = int(m.group(1))
            self.paths.append(
                {
                    "number": n,
                    "reader": m.group(2).strip(),
                    "goals": [c.strip() for c in m.group(3).split(",")],
                    "codes": [c.strip() for c in m.group(4).split(",")],
                    "pages": int(m.group(6).replace(",", "")),
                    "short": notes.get(n, (m.group(2), ""))[0],
                    "note": notes.get(n, ("", ""))[1],
                }
            )

    def _load_content(self):
        self.written: dict[str, dict] = {}
        for vy in sorted(glob.glob(os.path.join(self.root, "content/*/volume.yaml"))):
            v = load_yaml(vy) or {}
            vdir = os.path.dirname(vy)
            chapters = []
            for ch in v.get("chapters") or []:
                cy = os.path.join(vdir, ch, "chapter.yaml")
                if not os.path.exists(cy):
                    continue
                c = load_yaml(cy) or {}
                chapters.append(
                    {
                        "folder": ch,
                        "slug": re.sub(r"^\d+-", "", ch),
                        "number": int(ch.split("-")[0]),
                        "title": c.get("title", ch),
                        "concepts": c.get("concepts") or [],
                        "sources": c.get("sources") or [],
                    }
                )
            self.written[v["code"]] = {
                "dir": os.path.basename(vdir),
                "planned_chapters": len(v.get("chapters") or []),
                "chapters": chapters,
            }

    def _load_refs(self):
        self.refs: dict[str, dict] = {}
        for f in sorted(glob.glob(os.path.join(self.root, "refs/*.yaml"))):
            r = load_yaml(f)
            if isinstance(r, dict) and "key" in r:
                self.refs[r["key"]] = r

    def _load_concepts(self):
        self.concepts: dict[str, str] = {}
        for f in sorted(glob.glob(os.path.join(self.root, "concepts/*.yaml"))):
            for c in load_yaml(f) or []:
                if isinstance(c, dict) and "id" in c:
                    t = c.get("term") or {}
                    self.concepts[c["id"]] = t.get("en") if isinstance(t, dict) else str(t)

    def _load_banned(self) -> list[str]:
        p = os.path.join(self.root, "style/banned.yaml")
        if not os.path.exists(p):
            return []
        out = []
        for e in (load_yaml(p) or {}).get("entries", []):
            if e.get("context") or e.get("group") == "marks":
                continue
            out.append(str(e["phrase"]).lower())
        return out

    def head(self) -> str:
        try:
            return subprocess.run(["git", "-C", self.root, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        except Exception:
            return ""


# ---------------------------------------------------------------- curated data


def load_list(pattern: str) -> list[tuple[str, dict]]:
    out = []
    for f in sorted(glob.glob(os.path.join(DATA, pattern))):
        items = load_yaml(f) or []
        if not isinstance(items, list):
            die(f"{f}: expected a list")
        for it in items:
            out.append((os.path.relpath(f, ROOT), it))
    return out


class Data:
    def __init__(self):
        self.courses = load_list("courses/*.yaml")
        self.people = load_list("people/*.yaml")
        self.works = load_list("works/*.yaml")
        rp = os.path.join(DATA, "resources.yaml")
        self.resources = [("data/resources.yaml", r) for r in (load_yaml(rp) or [])] if os.path.exists(rp) else []
        ap = os.path.join(DATA, "aliases.yaml")
        self.aliases = load_yaml(ap) or {} if os.path.exists(ap) else {}
        lp = os.path.join(DATA, "handbook.lock")
        self.lock = load_yaml(lp) if os.path.exists(lp) else {}


# ---------------------------------------------------------------- the model


class Model:
    """The handbook and the curated data, joined."""

    def __init__(self, hb: Handbook, data: Data):
        self.hb = hb
        self.data = data
        self.assets = set(data.lock.get("assets") or [])
        self.works: dict[str, dict] = dict(hb.refs)
        self.extra_keys = set()
        for _, w in data.works:
            if "key" in w and w["key"] not in hb.refs:
                self.works[w["key"]] = w
                self.extra_keys.add(w["key"])

        # where each work is cited: key -> list of (volume, chapter folder)
        self.cited: dict[str, list[tuple[str, str]]] = collections.defaultdict(list)
        for code, wv in hb.written.items():
            for ch in wv["chapters"]:
                for k in ch["sources"]:
                    if k in self.works:
                        self.cited[k].append((code, ch["folder"]))
        self.work_volumes: dict[str, list[str]] = {}
        for k in self.works:
            vols = {v for v, _ in self.cited.get(k, [])}
            if k in self.extra_keys:
                vols |= set(self.works[k].get("volumes") or [])
            self.work_volumes[k] = sorted(vols, key=self.vol_index)
        self.volume_works: dict[str, list[str]] = collections.defaultdict(list)
        for k, vols in self.work_volumes.items():
            for v in vols:
                self.volume_works[v].append(k)

        # who needs whom
        self.needed_by: dict[str, list[str]] = collections.defaultdict(list)
        for code in hb.order:
            for p in hb.volumes[code].get("prerequisites") or []:
                self.needed_by[p].append(code)

        # courses, resources by volume and shelf
        self.courses = [c for _, c in data.courses]
        self.course_by_volume: dict[str, list[dict]] = collections.defaultdict(list)
        for c in self.courses:
            for v in c.get("volumes") or []:
                self.course_by_volume[v].append(c)
        self.resources = [r for _, r in data.resources]

        # people
        self._people()

    def vol_index(self, code: str) -> int:
        try:
            return self.hb.order.index(code)
        except ValueError:
            return 10**6

    def shelf_of(self, code: str) -> str:
        return self.hb.volumes[code]["shelf"] if code in self.hb.volumes else code_key(code)[0]

    # people: curated records joined with the authors of the works
    def _people(self):
        self.person_records: dict[str, dict] = {}
        self.alias: dict[str, str] = {}
        for _, p in self.data.people:
            self.person_records[p["id"]] = p
            for n in [p["name"], *(p.get("aliases") or [])]:
                self.alias[n] = p["id"]
        # data/aliases.yaml: other spellings of the name of one person, with no full record
        for e in self.data.aliases.get("people") or []:
            names = [e["name"], *(e.get("aliases") or [])]
            pid = next((self.alias[n] for n in names if n in self.alias), "name:" + e["name"])
            for n in names:
                self.alias.setdefault(n, pid)
        self.organizations = {pid for pid, p in self.person_records.items() if p.get("kind") == "organization"}
        self.organizations |= {self.pid(n) for n in self.data.aliases.get("organizations") or []}
        self.not_organizations = {self.pid(n) for n in self.data.aliases.get("not_organizations") or []}
        self.person_works: dict[str, list[str]] = collections.defaultdict(list)
        self.person_name: dict[str, str] = {}
        for k, r in self.works.items():
            # web pages (archives, histories, tables) do not make their editors the people of a subject
            if not self.work_volumes.get(k) or r.get("type") in ("web", "software"):
                continue
            seen = set()
            for a in authors_of(r):
                pid = self.pid(a)
                if pid in seen:
                    continue
                seen.add(pid)
                self.person_works[pid].append(k)
                self.person_name.setdefault(pid, a)
        for pid, p in self.person_records.items():
            self.person_name[pid] = p["name"]
        for e in self.data.aliases.get("people") or []:
            pid = self.pid(e["name"])
            if pid not in self.person_records:
                self.person_name[pid] = e["name"]
        # MacTutor biographies: a checked link, and the volumes that cite the biography
        self.mactutor: dict[str, str] = {}
        self.bio_volumes: dict[str, set] = collections.defaultdict(set)
        by_family = collections.defaultdict(list)
        for pid, name in self.person_name.items():
            by_family[family(name)].append(pid)
        for k, r in self.works.items():
            url = r.get("url") or ""
            if "mathshistory.st-andrews.ac.uk/Biographies/" not in url:
                continue
            subject = one_line(r.get("title", "")).strip('"')
            pid = self.alias.get(subject)
            if not pid:
                matches = [p for p in by_family.get(family(subject), []) if same_person(self.person_name[p], subject)]
                pid = matches[0] if len(matches) == 1 else "name:" + subject
            self.person_name.setdefault(pid, subject)
            # a person can have a biography and a quotations page: link the shorter URL, the biography
            if pid not in self.mactutor or (len(url), url) < (len(self.mactutor[pid]), self.mactutor[pid]):
                self.mactutor[pid] = url
            self.bio_volumes[pid] |= set(self.work_volumes.get(k) or [])
        # the volumes of a person
        self.person_volumes: dict[str, list[str]] = {}
        for pid in set(self.person_works) | set(self.person_records) | set(self.bio_volumes):
            vols = set(self.bio_volumes.get(pid, set()))
            for k in self.person_works.get(pid, []):
                vols |= set(self.work_volumes[k])
            vols |= set(self.person_records.get(pid, {}).get("volumes") or [])
            self.person_volumes[pid] = sorted(vols, key=self.vol_index)

    def pid(self, name: str) -> str:
        return self.alias.get(name, "name:" + name)

    def is_org(self, pid: str) -> bool:
        if pid in self.person_records or pid in self.organizations:
            return pid in self.organizations
        if pid in self.not_organizations:
            return False
        name = self.person_name.get(pid, "")
        return " " not in name or bool(ORG_WORDS.search(name))

    def person_shelves(self, pid: str) -> list[str]:
        rec = self.person_records.get(pid)
        first = list(rec["shelves"]) if rec and rec.get("shelves") else []
        counts = collections.Counter(self.shelf_of(v) for k in self.person_works.get(pid, []) for v in self.work_volumes[k])
        for v in self.bio_volumes.get(pid, ()):
            counts[self.shelf_of(v)] += 1
        letters = list(self.hb.shelves)
        rest = sorted(counts, key=lambda s: (s == "S", -counts[s], letters.index(s) if s in letters else 99))
        return first + [s for s in rest if s not in first]

    def person_link(self, pid: str) -> str:
        rec = self.person_records.get(pid)
        if rec:
            links = rec.get("links") or {}
            for k in PERSON_LINK_ORDER:
                if links.get(k):
                    return links[k]
        return self.mactutor.get(pid, "")

    def people_on_page(self) -> list[str]:
        if not hasattr(self, "_on_page"):
            out = []
            for pid in self.person_volumes:
                if self.is_org(pid):
                    continue
                if pid in self.person_records or pid in self.mactutor or len(self.person_works.get(pid, [])) >= 3:
                    out.append(pid)
            self._on_page = out
        return self._on_page


# ---------------------------------------------------------------- rendering


def work_link(r: dict) -> tuple[str, str]:
    """The main link of a work and a second DOI link, as in 01_structure.md, section 5."""
    url, doi, arxiv = r.get("url"), r.get("doi"), r.get("arxiv")
    doi_url = f"https://doi.org/{doi}" if doi else ""
    arxiv_url = f"https://arxiv.org/abs/{arxiv}" if arxiv else ""
    if r.get("open") and url:
        return url, doi_url
    if doi_url:
        return doi_url, ""
    if arxiv_url:
        return arxiv_url, ""
    if url:
        return url, ""
    return "", ""


def venue(r: dict) -> str:
    t = r.get("type")
    if t == "article":
        v = r.get("journal") or r.get("venue") or ""
    elif t in ("inproceedings", "incollection", "chapter"):
        v = r.get("booktitle") or r.get("venue") or ""
    elif t == "book":
        v = r.get("publisher") or ""
    elif t in ("web", "report", "notes", "thesis"):
        v = r.get("publisher") or r.get("institution") or r.get("school") or ""
    else:
        v = ""
    return one_line(v)


def work_line(m: Model, key: str, show_volumes: bool = False) -> str:
    r = m.works[key]
    title = label(r.get("title", key)).strip('"')
    main, extra = work_link(r)
    head = f"[{title}]({main})" if main else f"**{title}**"
    parts = []
    names = join_names(authors_of(r))
    if names:
        parts.append(names)
    if r.get("year"):
        parts.append(str(r["year"]))
    kind = KIND.get(r.get("type"), r.get("type") or "work")
    if r.get("open"):
        kind += " (free)"
    parts.append(kind)
    v = venue(r)
    if v and not (r.get("type") == "web" and "MacTutor" in v):
        parts.append(detex(v))
    desc = ", ".join(parts) + "."
    if extra:
        desc += f" [doi]({extra})."
    note = sentence(r.get("note"))
    if note:
        desc += " " + note
    if show_volumes and m.work_volumes.get(key):
        vols = m.work_volumes[key]
        shown = ", ".join(vol_ref(m, v) for v in vols[:6])
        if len(vols) > 6:
            shown += f" and {len(vols) - 6} more"
        desc += f" Cited in {shown}."
    return f"- {head} - {desc}"


def sort_works(m: Model, keys) -> list[str]:
    def k(key):
        r = m.works[key]
        return (KIND_GROUP.get(r.get("type"), 3), 0 if r.get("open") else 1, int(r.get("year") or 0), key)

    return sorted(keys, key=k)


def vol_file(m: Model, code: str) -> str:
    v = m.hb.volumes[code]
    return f"{code}-{v['slug']}.md"


def vol_ref(m: Model, code: str, prefix: str = "../volumes/") -> str:
    if code not in m.hb.volumes:
        return code
    return f"[{code}]({prefix}{vol_file(m, code)})"


def vol_title_link(m: Model, code: str, prefix: str = "../volumes/") -> str:
    v = m.hb.volumes[code]
    return f"[{code} {label(v['title'])}]({prefix}{vol_file(m, code)})"


def shelf_file(m: Model, letter: str) -> str:
    return f"{letter}-{anchor(m.hb.shelves[letter])}.md"


def level_text(v: dict) -> str:
    lv = LEVEL_NAMES.get(v["level"], v["level"])
    if v.get("year"):
        return f"{lv}, year {v['year']}"
    if v.get("grades"):
        g = v["grades"]
        return f"{lv}, grade {g[0]}" if len(g) == 1 else f"{lv}, grades {g[0]} to {g[-1]}"
    return lv


def read_links(m: Model, code: str) -> list[str]:
    v = m.hb.volumes[code]
    out = []
    if v.get("status") in ("released", "writing") and code in m.hb.written:
        out.append(f"[Read online]({SITE}/read/{code.lower()}/)")
        d = m.hb.written[code]["dir"]
        for ext, name in (("pdf", "PDF"), ("epub", "EPUB")):
            if f"{d}.{ext}" in m.assets:
                out.append(f"[{name}]({RELEASE_DOWNLOAD}/{d}.{ext})")
        for ext, name in (("pdf", "PDF in Vietnamese"), ("epub", "EPUB in Vietnamese")):
            if f"{d}-vi.{ext}" in m.assets:
                out.append(f"[{name}]({RELEASE_DOWNLOAD}/{d}-vi.{ext})")
    return out


def course_line(c: dict, prefix: str = "../volumes/", m: Model | None = None) -> str:
    who = [c.get("institution", "")]
    if c.get("instructors"):
        who.append(join_names(c["instructors"]))
    if c.get("term"):
        who.append(str(c["term"]))
    mats = ", ".join(sorted(c.get("materials") or []))
    if mats:
        who.append(mats)
    title = label(c["title"])
    if c.get("number"):
        title = f"{label(str(c['number']))} {title}"
    desc = ", ".join(x for x in who if x)
    if c.get("free"):
        desc += " (free)"
    desc += ". " + sentence(c.get("note"))
    if m is not None and c.get("volumes"):
        desc += " For " + ", ".join(vol_ref(m, v, prefix) for v in c["volumes"]) + "."
    return f"- [{title}]({c['url']}) - {desc}"


def person_years(rec: dict) -> str:
    if rec.get("born") and rec.get("died"):
        return f"{rec['born']} to {rec['died']}"
    if rec.get("born"):
        return f"born {rec['born']}"
    return ""


def person_line(m: Model, pid: str, prefix: str = "../volumes/") -> str:
    name = m.person_name[pid]
    link = m.person_link(pid)
    head = f"[{label(name)}]({link})" if link else f"**{label(name)}**"
    rec = m.person_records.get(pid, {})
    parts = [x for x in (person_years(rec), one_line(rec.get("field"))) if x]
    desc = (", ".join(parts) + ". ") if parts else ""
    if rec.get("note"):
        desc += sentence(rec["note"]) + " "
    nw = len(m.person_works.get(pid, []))
    vols = m.person_volumes.get(pid, [])
    if vols:
        shown = ", ".join(vol_ref(m, v, prefix) for v in vols[:8])
        if len(vols) > 8:
            shown += f" and {len(vols) - 8} more"
        desc += f"Volumes: {shown}."
    if nw:
        desc += f" Cited works: {nw}."
    elif pid in m.mactutor and not rec:
        desc += " Cited through the MacTutor biography."
    desc = desc.strip()
    if not desc:
        desc = "Cited in the handbook."
    desc = desc[0].upper() + desc[1:]
    return f"- {head} - {desc}"


def resource_line(r: dict) -> str:
    desc = sentence(r.get("note"))
    if r.get("free"):
        desc = "Free. " + desc
    return f"- [{label(r['title'])}]({r['url']}) - {desc}"


# ---------------------------------------------------------------- pages


class Pages:
    def __init__(self, m: Model):
        self.m = m
        self.hb = m.hb
        self.files: dict[str, str] = {}

    def put(self, path: str, lines: list[str]):
        text = "\n".join(lines).rstrip() + "\n"
        text = re.sub(r"\n{3,}", "\n\n", text)
        self.files[path] = text

    def footer(self, link: bool = True) -> list[str]:
        lock = self.m.data.lock
        commit = (lock.get("commit") or self.hb.head() or "unknown")[:7]
        when = lock.get("date", "")
        day = ""
        if when:
            try:
                d = dt.datetime.fromisoformat(str(when).replace("Z", "+00:00"))
                day = f", {d.day} {d.strftime('%B %Y')}"
            except ValueError:
                day = ""
        rel = f", release {lock['release']}" if lock.get("release") else ""
        source = f"[math3-handbook](https://github.com/{HANDBOOK_REPO})" if link else "math3-handbook"
        return [
            "",
            "---",
            "",
            f"Generated from {source} at commit `{commit}`{day}{rel}. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.",
        ]

    def build(self):
        self.readme()
        for letter in self.hb.shelves:
            self.shelf(letter)
        for code in self.hb.order:
            self.volume(code)
        self.paths()
        self.books()
        self.free()
        self.recent()
        self.history()
        self.people()
        self.courses()
        self.resources()
        return self.files

    # README
    def readme(self):
        m, hb = self.m, self.hb
        nvol = len(hb.order)
        nrel = sum(1 for c in hb.order if hb.volumes[c].get("status") == "released")
        nch = sum(len(w["chapters"]) for w in hb.written.values())
        nworks = sum(1 for k in m.works if m.work_volumes.get(k))
        nfree = sum(1 for k in m.works if m.work_volumes.get(k) and m.works[k].get("open"))
        L = [
            "# Awesome Math 3.0 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
            "",
            "> Courses, books, papers, notes and people for learning mathematics alone, from counting to research, in the order of the [Math 3.0 handbook](https://math3.tamnd.com).",
            "",
            f"The list follows the map of Math 3.0: ten shelves, six levels and {nvol} volumes, each with the volumes it needs. "
            f"For the {nrel} released volumes and the volumes being written, it lists the sources of each of their {nch} chapters: "
            f"{nworks:,} books, papers and notes, {nfree:,} of them free, each with one sentence that says what it gives you. "
            "Courses, people and general resources are added by hand, and every link is checked.",
            "",
            "## Contents",
            "",
            "- [How to use this list](#how-to-use-this-list)",
            "- [Reading paths](#reading-paths)",
        ]
        for name in hb.shelves.values():
            L.append(f"- [{name}](#{anchor(name)})")
        L += [
            "- [Across the shelves](#across-the-shelves)",
            "- [General resources](#general-resources)",
            "",
            "## How to use this list",
            "",
            "First, pick the reading path below that fits your goal, or the volume you want to reach. Skip a volume whose subject you know. Each volume page says what it needs.",
            "",
            'Then open the volume page. It links the handbook volume, then the books, papers, courses and people for each chapter. Read the handbook volume, and keep one of the books under "Start here" open for a second view.',
            "",
            "Use a course for practice. The courses give lectures, problem sets and exams with solutions.",
            "",
            "## Reading paths",
            "",
            "Each path is the list of volumes that a reader needs for a goal, in an order where each volume comes after the volumes it needs. Paths 1 to 13 assume path 0, or the same school knowledge.",
            "",
        ]
        for p in hb.paths:
            L.append(
                f"- [{p['reader'][0].upper() + p['reader'][1:]}](topics/paths.md#{anchor(path_heading(p))}) - {plural(len(p['codes']), 'volume')}, about {p['pages']:,} pages, ending at {', '.join(p['goals'])}."
            )
        for letter, name in hb.shelves.items():
            L += ["", f"## {name}", ""]
            intro = hb.shelf_intro.get(letter, "")
            first = re.split(r"(?<=\.) ", intro)[0] if intro else ""
            L.append(f"{first} The [shelf page](shelves/{shelf_file(m, letter)}) has the most cited books, the people and the courses of the shelf.".strip())
            codes = [c for c in hb.order if hb.volumes[c]["shelf"] == letter]
            for lv in hb.levels:
                group = [c for c in codes if hb.volumes[c]["level"] == lv]
                if not group:
                    continue
                L += ["", f"### {LEVEL_NAMES[lv]} ({letter})", ""]
                for c in group:
                    L.append(self.volume_line(c, "volumes/", short=True))
        L += [
            "",
            "## Across the shelves",
            "",
            "- [Books](topics/books.md) - Every book that the handbook cites, by shelf, the most cited first.",
            "- [Free works](topics/free.md) - Every cited work that you can read for free, by shelf.",
            "- [Recent results](topics/recent.md) - Papers, preprints and reports from 2020 on, by shelf, with the ones that are not refereed marked.",
            "- [History](topics/history.md) - Biographies and histories from the MacTutor archive, by shelf.",
            "- [People](topics/people.md) - The mathematicians behind each shelf, with their cited works.",
            "- [Courses](topics/courses.md) - Open university courses, by shelf and level.",
            "",
            "## General resources",
            "",
        ]
        if m.resources:
            for gid, gname in RESOURCE_GROUPS:
                items = [r for r in m.resources if r.get("group") == gid]
                if items:
                    L += ["", f"### {gname}", ""]
                    L += [resource_line(r) for r in sorted(items, key=lambda r: r["title"].lower())]
            L += ["", "The full list is on the [resources page](topics/resources.md)."]
        else:
            L.append("The [resources page](topics/resources.md) lists search engines, reference works, question sites, formal mathematics and software.")
        L += [
            "",
            "## Contributing",
            "",
            "Additions are welcome. Read the [contributing guide](CONTRIBUTING.md) first: each entry is a record in `data/`, its link must be opened and checked, and the pages are generated. The structure and the references come from [math3-handbook](https://github.com/tamnd/math3-handbook); a change to them goes there.",
            "",
            "The list and its data are under [CC0 1.0](LICENSE). The tools are under the [MIT license](LICENSE-CODE).",
        ]
        L += self.footer(link=False)
        # awesome-lint asks for full URLs in the list items of the README
        L = [re.sub(r"\]\((?![a-z]+:|#)([^)]+)\)", lambda mm: f"]({BLOB}{mm.group(1)})", line) for line in L]
        self.put("README.md", L)

    def volume_line(self, code: str, prefix: str, short: bool = False) -> str:
        m, v = self.m, self.hb.volumes[code]
        bits = [level_text(v) + ", " + STATUS_NAMES.get(v.get("status"), v.get("status", ""))]
        prereq = v.get("prerequisites") or []
        if prereq:
            bits.append("needs " + ", ".join(prereq))
        desc = "; ".join(bits) + "."
        links = read_links(m, code)
        if short:
            links = [l.replace("[Read online]", "[online]") for l in links if "Vietnamese" not in l]
        if links:
            desc += " Read: " + ", ".join(links) + "."
        counts = []
        nw = len(m.volume_works.get(code, []))
        if nw:
            counts.append(plural(nw, "work"))
        nc = len(m.course_by_volume.get(code, []))
        if nc:
            counts.append(plural(nc, "course"))
        if counts:
            t = ", ".join(counts)
            desc += " " + t[0].upper() + t[1:] + "."
        return f"- [{code} {label(v['title'])}]({prefix}{vol_file(m, code)}) - {desc[0].upper() + desc[1:]}"

    # shelf page
    def shelf(self, letter: str):
        m, hb = self.m, self.hb
        name = hb.shelves[letter]
        L = [f"# {name}", "", f"[Awesome Math 3.0](../README.md) / {name}", ""]
        if hb.shelf_intro.get(letter):
            L += [hb.shelf_intro[letter], ""]
        codes = [c for c in hb.order if hb.volumes[c]["shelf"] == letter]
        L += ["## Volumes", ""]
        for lv in hb.levels:
            group = [c for c in codes if hb.volumes[c]["level"] == lv]
            if group:
                L += [f"### {LEVEL_NAMES[lv]}", ""]
                L += [self.volume_line(c, "../volumes/") for c in group]
                L.append("")
        # most cited books of the shelf
        cnt = collections.Counter()
        for c in codes:
            for k in m.volume_works.get(c, []):
                if m.works[k].get("type") == "book":
                    cnt[k] += sum(1 for v, _ in m.cited.get(k, []) if m.shelf_of(v) == letter) or 1
        top = sorted(cnt, key=lambda k: (-cnt[k], 0 if m.works[k].get("open") else 1, k))[:15]
        if top:
            L += ["## Most cited books", "", "The books that the chapters of this shelf cite most often.", ""]
            L += [work_line(m, k, show_volumes=True) for k in top]
            L.append("")
        courses = [c for c in m.courses if any(m.shelf_of(v) == letter for v in c.get("volumes") or [])]
        if courses:
            L += ["## Courses", ""]
            for lv in hb.levels:
                group = [c for c in courses if c.get("level") == lv]
                if group:
                    L += [f"### {LEVEL_NAMES[lv]}", ""]
                    L += [course_line(c, "../volumes/", m) for c in sorted(group, key=lambda c: (c.get("institution", ""), c["title"]))]
                    L.append("")
        tools = sorted((r for r in m.resources if letter in (r.get("shelves") or [])), key=lambda r: label(r["title"]).lower())
        if tools:
            L += ["## Resources", "", "The general resources that are most useful for this shelf. All resources are on the [resources page](../topics/resources.md).", ""]
            L += [resource_line(r) for r in tools] + [""]
        if any(m.person_shelves(p)[:1] == [letter] for p in m.people_on_page()):
            L += ["## People", "", f"The people of this shelf are on the [people page](../topics/people.md#{anchor(name)})."]
        L += self.footer()
        self.put(f"shelves/{shelf_file(m, letter)}", L)

    # volume page
    def volume(self, code: str):
        m, hb = self.m, self.hb
        v = hb.volumes[code]
        shelf = hb.shelves[v["shelf"]]
        plan = hb.plans.get(code, {})
        written = hb.written.get(code)
        L = [f"# {code} {v['title']}", "", f"[Awesome Math 3.0](../README.md) / [{shelf}](../shelves/{shelf_file(m, v['shelf'])}) / {code}", ""]
        status = STATUS_NAMES.get(v.get("status"), v.get("status", ""))
        size = f"{v['budget']:,} pages" if v.get("budget") else ""
        L.append(f"{level_text(v)}. Status: {status}. Size: {size}." if size else f"{level_text(v)}. Status: {status}.")
        if written and v.get("status") == "writing":
            L[-1] += f" {len(written['chapters'])} of {written['planned_chapters']} chapters written."
        L.append("")
        links = read_links(m, code)
        if links:
            L += ["## Read it", ""] + [f"- {l} - {READ_NOTE[l.split('](')[0][1:]]}" for l in links] + [""]
        pre = v.get("prerequisites") or []
        nb = m.needed_by.get(code, [])
        if pre or nb:
            L += ["## Before and after", ""]
            if pre:
                L.append("Read first: " + ", ".join(vol_title_link(m, c) for c in pre) + ".")
                L.append("")
            if nb:
                L.append("Read next: " + ", ".join(vol_title_link(m, c) for c in nb) + ".")
                L.append("")
        if plan.get("Why read it") or plan.get("Milestone"):
            L += ["## Why read it", ""]
            if plan.get("Why read it"):
                L += [plan["Why read it"], ""]
            if plan.get("Milestone"):
                L += [f"**Milestone.** {plan['Milestone']}", ""]
        works = m.volume_works.get(code, [])
        books = [k for k in works if m.works[k].get("type") == "book"]
        if books:
            cnt = {k: sum(1 for vv, _ in m.cited.get(k, []) if vv == code) for k in books}
            start = sorted(books, key=lambda k: (-cnt[k], 0 if m.works[k].get("open") else 1, -int(m.works[k].get("year") or 0), k))[:5]
            if sum(1 for k in start if cnt[k] >= 2) >= 3:
                start = [k for k in start if cnt[k] >= 2]
            L += ["## Start here", "", "The books that most chapters of this volume cite.", ""]
            L += [work_line(m, k) for k in start]
            L.append("")
        if written and written["chapters"]:
            L += ["## Chapters", ""]
            online = v.get("status") in ("released", "writing")
            for ch in written["chapters"]:
                L += [f"### {ch['number']}. {detex(ch['title'])}", ""]
                if online:
                    L += [f"[Read the chapter online]({SITE}/read/{code.lower()}/{ch['slug']}/).", ""]
                terms = [hb.concepts.get(c, c.replace("-", " ")) for c in ch["concepts"]]
                if terms:
                    shown = ", ".join(detex(t) for t in terms[:8])
                    if len(terms) > 8:
                        shown += f" and {len(terms) - 8} more"
                    L += [f"Key ideas: {shown}.", ""]
                keys = [k for k in dict.fromkeys(ch["sources"]) if k in m.works]
                L += [work_line(m, k) for k in sort_works(m, keys)]
                L.append("")
        elif plan.get("Chapters") and not plan["Chapters"].startswith("See "):
            L += ["## Chapters in the plan", "", plan["Chapters"], ""]
        extra = [k for k in works if k in m.extra_keys]
        if extra:
            L += ["## More works", "", "Works that the handbook does not cite yet, chosen for this volume.", ""]
            L += [work_line(m, k) for k in sort_works(m, extra)]
            L.append("")
        if plan.get("Sources") and not (written and written["chapters"]):
            L += ["## Sources in the plan", "", plan["Sources"], ""]
        courses = m.course_by_volume.get(code, [])
        if courses:
            L += ["## Courses", ""]
            L += [course_line(c) for c in sorted(courses, key=lambda c: (c.get("institution", ""), c["title"]))]
            L.append("")
        # people
        pc = collections.Counter()
        for k in works:
            if m.works[k].get("type") in ("web", "software"):
                continue
            for a in authors_of(m.works[k]):
                pid = m.pid(a)
                if not m.is_org(pid):
                    pc[pid] += 1
        for pid, rec in m.person_records.items():
            if code in (rec.get("volumes") or []) and rec.get("kind") != "organization":
                pc[pid] += 100
        people = [p for p in sorted(pc, key=lambda p: (-pc[p], m.person_name[p])) if pc[p] >= 2][:12]
        if people:
            L += ["## People", "", "The people whose works this volume cites most, and the people chosen for it.", ""]
            L += [person_line(m, p) for p in people]
            L.append("")
        recent = [k for k in works if int(m.works[k].get("year") or 0) >= 2020 and m.works[k].get("type") != "book"]
        if recent:
            L += ["## Recent results", "", "Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.", ""]
            recent.sort(key=lambda k: (-int(m.works[k].get("year") or 0), k))
            L += [work_line(m, k) for k in recent]
            L.append("")
        if plan.get("Recent research"):
            L += ["### Recent research in the plan", "", plan["Recent research"], ""]
        if plan.get("Mathlib"):
            L += [
                "## Formal mathematics",
                "",
                "Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:",
                "",
                plan["Mathlib"],
                "",
            ]
        L += self.footer()
        self.put(f"volumes/{vol_file(m, code)}", L)

    # topic pages
    def topic(self, path: str, title: str, intro: str, body: list[str]):
        L = [f"# {title}", "", f"[Awesome Math 3.0](../README.md) / {title}", "", intro, ""] + body
        L += self.footer()
        self.put(path, L)

    def by_shelf(self, keys, header_note: str = "", show_volumes=True, order=None) -> list[str]:
        """Works grouped by their first shelf (the shelf of the first volume that cites them)."""
        m, hb = self.m, self.hb
        groups = collections.defaultdict(list)
        for k in keys:
            vols = m.work_volumes.get(k)
            if vols:
                groups[m.shelf_of(vols[0])].append(k)
        L = []
        for letter, name in hb.shelves.items():
            ks = groups.get(letter)
            if not ks:
                continue
            L += [f"## {name}", ""]
            if header_note:
                L += [header_note.format(n=len(ks)), ""]
            ks = order(ks) if order else sort_works(m, ks)
            L += [work_line(m, k, show_volumes=show_volumes) for k in ks]
            L.append("")
        return L

    def paths(self):
        m, hb = self.m, self.hb
        body = []
        for p in hb.paths:
            body += [
                f"## {path_heading(p)}",
                "",
                f"For: {p['reader']}. Goals: {', '.join(vol_title_link(m, c) for c in p['goals'] if c in hb.volumes)}. {plural(len(p['codes']), 'volume')}, about {p['pages']:,} pages.",
                "",
            ]
            if p["note"]:
                body += [p["note"], ""]
            for i, c in enumerate(p["codes"], 1):
                if c in hb.volumes:
                    v = hb.volumes[c]
                    body.append(f"{i}. {vol_title_link(m, c)}, {STATUS_NAMES.get(v.get('status'), '')}.")
            body.append("")
        self.topic(
            "topics/paths.md",
            "Reading paths",
            "A reading path is the list of volumes that one kind of reader needs, in an order where each volume comes after the volumes it needs. Drop a volume whose subject you know. The paths come from the roadmap of the handbook.",
            body,
        )

    def books(self):
        m = self.m
        keys = [k for k in m.works if m.works[k].get("type") == "book" and m.work_volumes.get(k)]

        def order(ks):
            return sorted(ks, key=lambda k: (-len(m.cited.get(k, [])), 0 if m.works[k].get("open") else 1, k))

        self.topic(
            "topics/books.md",
            "Books",
            f"The {len(keys):,} books that the handbook cites, each under the shelf of the first volume that cites it, the most cited first.",
            self.by_shelf(keys, "{n} books.", order=order),
        )

    def free(self):
        m = self.m
        keys = [k for k in m.works if m.works[k].get("open") and m.work_volumes.get(k)]
        self.topic(
            "topics/free.md",
            "Free works",
            f"The {len(keys):,} cited works that you can read for free: books with a free edition from the author or the publisher, open access papers, lecture notes and web pages.",
            self.by_shelf(keys, "{n} free works."),
        )

    def recent(self):
        m = self.m
        keys = [k for k in m.works if int(m.works[k].get("year") or 0) >= 2020 and m.works[k].get("type") != "book" and m.work_volumes.get(k)]

        def order(ks):
            return sorted(ks, key=lambda k: (-int(m.works[k].get("year") or 0), k))

        self.topic(
            "topics/recent.md",
            "Recent results",
            f"The {len(keys):,} cited papers, preprints and reports from 2020 on, the newest first. A note that says the work is not refereed means that no journal has yet checked it; read it with care.",
            self.by_shelf(keys, "{n} works.", order=order),
        )

    def history(self):
        m = self.m
        keys = [k for k in m.works if "mathshistory.st-andrews.ac.uk" in (m.works[k].get("url") or "") and m.work_volumes.get(k)]
        self.topic(
            "topics/history.md",
            "History",
            "Biographies and histories from the [MacTutor History of Mathematics Archive](https://mathshistory.st-andrews.ac.uk/) of the University of St Andrews that the handbook cites, by shelf.",
            self.by_shelf(keys),
        )

    def people(self):
        m, hb = self.m, self.hb
        ids = m.people_on_page()
        groups = collections.defaultdict(list)
        for pid in ids:
            sh = m.person_shelves(pid)
            if sh:
                groups[sh[0]].append(pid)
        body = []
        for letter, name in hb.shelves.items():
            ps = groups.get(letter)
            if not ps:
                continue
            ps.sort(key=lambda p: (-len(m.person_volumes.get(p, [])), -len(m.person_works.get(p, [])), m.person_name[p].split()[-1], m.person_name[p]))
            body += [f"## {name}", ""]
            body += [person_line(m, p) for p in ps]
            body.append("")
        orgs = [pid for pid in m.person_records if m.person_records[pid].get("kind") == "organization"]
        if orgs:
            body += ["## Organizations", ""] + [person_line(m, p) for p in sorted(orgs)] + [""]
        self.topic(
            "topics/people.md",
            "People",
            "The mathematicians behind each shelf: the people that the handbook cites in at least three works, the people with a MacTutor biography in the handbook, and the people chosen by hand. Each person is under the shelf where most of their cited work is. A link goes to the person's own page or to their MacTutor biography.",
            body,
        )

    def courses(self):
        m, hb = self.m, self.hb
        body = []
        for letter, name in hb.shelves.items():
            cs = [c for c in m.courses if c.get("volumes") and m.shelf_of(c["volumes"][0]) == letter]
            if not cs:
                continue
            body += [f"## {name}", ""]
            for lv in hb.levels:
                group = [c for c in cs if c.get("level") == lv]
                if group:
                    body += [f"### {LEVEL_NAMES[lv]} ({letter})", ""]
                    body += [course_line(c, "../volumes/", m) for c in sorted(group, key=lambda c: (c.get("institution", ""), c["title"]))]
                    body.append("")
        if not body:
            body = ["The courses are being added. See the [contributing guide](../CONTRIBUTING.md) to add one.", ""]
        self.topic(
            "topics/courses.md",
            "Courses",
            "University courses with open materials: lecture notes, videos, problem sets and exams. Each course says which volumes it covers. Every link was opened and checked on the date in its record.",
            body,
        )

    def resources(self):
        m = self.m
        body = []
        for gid, gname in RESOURCE_GROUPS:
            items = [r for r in m.resources if r.get("group") == gid]
            if items:
                body += [f"## {gname}", ""] + [resource_line(r) for r in sorted(items, key=lambda r: r["title"].lower())] + [""]
        if not body:
            body = ["The resources are being added.", ""]
        self.topic("topics/resources.md", "General resources", "Places to search, look up, ask and compute, for all of mathematics.", body)


def path_heading(p: dict) -> str:
    return f"{p['number']}. {p['short']}"


# ---------------------------------------------------------------- checks

DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")
ARXIV_RE = re.compile(r"^(\d{4}\.\d{4,5}|[a-z\-]+(\.[A-Z]{2})?/\d{7})(v\d+)?$")
DASHES = ("\u2013", "\u2014")
COURSE_FIELDS = {"id", "title", "number", "institution", "instructors", "term", "url", "materials", "free", "level", "volumes", "chapters", "note", "checked"}
COURSE_REQ = {"id", "title", "institution", "url", "materials", "free", "level", "volumes", "note", "checked"}
PERSON_FIELDS = {"id", "kind", "name", "aliases", "born", "died", "shelves", "volumes", "field", "note", "links", "checked"}
PERSON_REQ = {"id", "name", "note", "links", "checked"}
PERSON_LINKS = set(PERSON_LINK_ORDER)
RESOURCE_FIELDS = {"id", "group", "title", "url", "free", "shelves", "note", "checked"}
RESOURCE_REQ = {"id", "group", "title", "url", "free", "note", "checked"}
WORK_REQ = {"key", "type", "title", "year", "volumes", "note", "checked"}


class Checker:
    def __init__(self, hb: Handbook, data: Data):
        self.hb, self.data = hb, data
        self.faults: list[str] = []
        self.warnings: list[str] = []

    def fault(self, where, msg):
        self.faults.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")

    def note(self, where, text):
        t = one_line(text)
        if not t:
            self.fault(where, "empty note")
            return
        if any(d in t for d in DASHES):
            self.fault(where, "note has an em dash or an en dash")
        if len(t.split()) > 40:
            self.fault(where, f"note has {len(t.split())} words (at most 40)")
        if t[-1] not in ".!?":
            self.fault(where, "note does not end with a full stop")
        low = re.sub(r"\$[^$]*\$", "", t.lower())
        for w in self.hb.banned:
            if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", low):
                self.fault(where, f"note uses the banned word {w!r}")

    def url(self, where, u, seen: dict):
        if not isinstance(u, str) or not u.startswith("https://") or " " in u:
            self.fault(where, f"bad URL {u!r} (must be https, no spaces)")
            return
        if u in seen:
            self.fault(where, f"URL also in {seen[u]}")
        seen[u] = where

    def checked(self, where, d):
        if not d:
            self.fault(where, "no checked date")
            return
        try:
            day = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
        except ValueError:
            self.fault(where, f"bad checked date {d!r}")
            return
        today = dt.date.today()
        if day > today:
            self.fault(where, "checked date in the future")
        elif (today - day).days > 366:
            self.warn(where, "checked more than a year ago")

    def fields(self, where, rec, allowed, required):
        for f in required - set(rec):
            self.fault(where, f"missing field {f}")
        for f in set(rec) - allowed:
            self.fault(where, f"unknown field {f}")

    def volumes(self, where, codes):
        for c in codes or []:
            if c not in self.hb.volumes:
                self.fault(where, f"unknown volume {c}")

    def aliases(self):
        al = self.data.aliases
        w = "data/aliases.yaml"
        for k in set(al) - {"people", "organizations", "not_organizations"}:
            self.fault(w, f"unknown key {k!r}")
        authors = {a for r in self.hb.refs.values() for a in authors_of(r)}
        authors |= {one_line(r.get("title", "")).strip('"') for r in self.hb.refs.values() if "mathshistory.st-andrews.ac.uk/Biographies/" in (r.get("url") or "")}
        records = {n for _, p in self.data.people for n in [p.get("name"), *(p.get("aliases") or [])]}
        seen: dict[str, str] = {}
        for e in al.get("people") or []:
            if not isinstance(e, dict) or "name" not in e:
                self.fault(w, f"entry without a name: {e!r}")
                continue
            self.fields(f"{w}:{e['name']}", e, {"name", "aliases"}, {"name", "aliases"})
            names = [e["name"], *(e.get("aliases") or [])]
            for n in names:
                if n in seen:
                    self.fault(w, f"{n!r} is in the entries of {seen[n]!r} and {e['name']!r}")
                seen[n] = e["name"]
            for n in e.get("aliases") or []:
                if n not in authors and n not in records:
                    self.warn(w, f"{n!r} is not an author in the handbook")
            if not e.get("aliases"):
                self.fault(w, f"{e['name']!r} has no aliases")
        for key in ("organizations", "not_organizations"):
            for n in al.get(key) or []:
                if n not in authors and n not in records:
                    self.warn(w, f"{key}: {n!r} is not an author in the handbook")
        both = set(al.get("organizations") or []) & set(al.get("not_organizations") or [])
        for n in sorted(both):
            self.fault(w, f"{n!r} is in organizations and in not_organizations")

    def run(self):
        hb = self.hb
        ids = {}
        urls = {}
        self.aliases()
        for f, c in self.data.courses:
            w = f"{f}:{c.get('id', '?')}"
            self.fields(w, c, COURSE_FIELDS, COURSE_REQ)
            if c.get("id") in ids:
                self.fault(w, f"id also in {ids[c['id']]}")
            ids[c.get("id")] = f
            self.url(w, c.get("url"), urls)
            self.volumes(w, c.get("volumes"))
            if c.get("level") not in hb.levels:
                self.fault(w, f"unknown level {c.get('level')!r}")
            bad = set(c.get("materials") or []) - COURSE_MATERIALS
            if bad:
                self.fault(w, f"unknown materials {sorted(bad)}")
            for ch in c.get("chapters") or []:
                code, _, folder = str(ch).partition("/")
                wv = hb.written.get(code)
                if not wv or folder not in [x["folder"] for x in wv["chapters"]]:
                    self.fault(w, f"unknown chapter {ch}")
            self.note(w, c.get("note"))
            self.checked(w, c.get("checked"))
        urls = {}
        names = {}
        for f, p in self.data.people:
            w = f"{f}:{p.get('id', '?')}"
            self.fields(w, p, PERSON_FIELDS, PERSON_REQ)
            if p.get("id") in ids:
                self.fault(w, f"id also in {ids[p['id']]}")
            ids[p.get("id")] = f
            if p.get("kind") not in (None, "organization"):
                self.fault(w, f"unknown kind {p['kind']!r}")
            if p.get("kind") != "organization" and not p.get("shelves"):
                self.fault(w, "missing field shelves")
            for s in p.get("shelves") or []:
                if s not in hb.shelves:
                    self.fault(w, f"unknown shelf {s}")
            self.volumes(w, p.get("volumes"))
            if p.get("died") and not p.get("born"):
                self.fault(w, "died but no born")
            for n in [p.get("name"), *(p.get("aliases") or [])]:
                if n in names and names[n] != p.get("id"):
                    self.fault(w, f"name {n!r} also belongs to {names[n]}")
                names[n] = p.get("id")
            links = p.get("links") or {}
            if not links:
                self.fault(w, "no links")
            for k, u in links.items():
                if k not in PERSON_LINKS:
                    self.fault(w, f"link kind {k!r} not allowed (allowed: {', '.join(PERSON_LINK_ORDER)})")
                self.url(f"{w}.{k}", u, urls)
                if isinstance(u, str) and re.search(r"mailto:|twitter\.com|x\.com|facebook\.com|instagram\.com|linkedin\.com", u):
                    self.fault(w, "private or social media link")
            self.note(w, p.get("note"))
            self.checked(w, p.get("checked"))
        urls = {}
        for f, wk in self.data.works:
            w = f"{f}:{wk.get('key', '?')}"
            for fld in WORK_REQ - set(wk):
                self.fault(w, f"missing field {fld}")
            if wk.get("key") in hb.refs:
                self.fault(w, "key exists in the handbook refs; the list prints the handbook record")
            if wk.get("key") in ids:
                self.fault(w, f"key also in {ids[wk['key']]}")
            ids[wk.get("key")] = f
            if wk.get("type") not in KIND:
                self.fault(w, f"unknown type {wk.get('type')!r}")
            if not (wk.get("doi") or wk.get("url") or wk.get("arxiv") or wk.get("isbn")):
                self.fault(w, "needs doi, url, arxiv or isbn")
            if wk.get("doi") and not DOI_RE.match(str(wk["doi"])):
                self.fault(w, f"bad DOI {wk['doi']!r}")
            if wk.get("arxiv") and not ARXIV_RE.match(str(wk["arxiv"])):
                self.fault(w, f"bad arXiv identifier {wk['arxiv']!r}")
            if wk.get("url"):
                self.url(w, wk["url"], urls)
            self.volumes(w, wk.get("volumes"))
            self.note(w, wk.get("note"))
            self.checked(w, wk.get("checked"))
        urls = {}
        groups = {g for g, _ in RESOURCE_GROUPS}
        for f, r in self.data.resources:
            w = f"{f}:{r.get('id', '?')}"
            self.fields(w, r, RESOURCE_FIELDS, RESOURCE_REQ)
            if r.get("id") in ids:
                self.fault(w, f"id also in {ids[r['id']]}")
            ids[r.get("id")] = f
            if r.get("group") not in groups:
                self.fault(w, f"unknown group {r.get('group')!r}")
            for s in r.get("shelves") or []:
                if s not in hb.shelves:
                    self.fault(w, f"unknown shelf {s}")
            self.url(w, r.get("url"), urls)
            self.note(w, r.get("note"))
            self.checked(w, r.get("checked"))
        return self


def check_internal_links(files: dict[str, str]) -> list[str]:
    anchors = {}
    for path, text in files.items():
        a = set()
        for h in re.findall(r"^#{1,6} (.+)$", text, re.M):
            a.add(anchor(h))
        anchors[path] = a
    faults = []
    for path, text in files.items():
        base = os.path.dirname(path)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if target.startswith(BLOB):
                file, _, frag = target[len(BLOB) :].partition("#")
                target = os.path.relpath(file, base or ".") + (f"#{frag}" if frag else "")
            elif re.match(r"[a-z]+:", target):
                continue
            file, _, frag = target.partition("#")
            dest = os.path.normpath(os.path.join(base, file)) if file else path
            if dest not in files and not os.path.exists(os.path.join(ROOT, dest)):
                faults.append(f"{path}: link to missing file {target}")
            elif frag and dest in anchors and frag not in anchors[dest]:
                faults.append(f"{path}: link to missing anchor {target}")
    return faults


# ---------------------------------------------------------------- commands


def handbook_dir(arg: str | None) -> str:
    if arg:
        return os.path.abspath(os.path.expanduser(arg))
    env = os.environ.get("MATH3_HANDBOOK")
    if env:
        return env
    return os.path.join(CACHE, "handbook")


def generate(hb_dir: str):
    hb = Handbook(hb_dir)
    data = Data()
    m = Model(hb, data)
    return hb, data, m, Pages(m).build()


def cmd_build(args) -> int:
    hb, data, m, files = generate(handbook_dir(args.handbook))
    problems = check_internal_links(files)
    if args.check:
        stale = []
        for path, text in files.items():
            p = os.path.join(ROOT, path)
            if not os.path.exists(p) or open(p, encoding="utf-8").read() != text:
                stale.append(path)
        for d in GENERATED_DIRS:
            for p in glob.glob(os.path.join(ROOT, d, "*.md")):
                rel = os.path.relpath(p, ROOT)
                if rel not in files:
                    stale.append(rel + " (not generated)")
        for p in problems:
            print("fault:", p)
        if stale:
            print(f"{len(stale)} generated files are not current, for example: {', '.join(stale[:5])}")
            print("run: uv run tools/awesome.py build")
        return 1 if stale or problems else 0
    for d in GENERATED_DIRS:
        for p in glob.glob(os.path.join(ROOT, d, "*.md")):
            if os.path.relpath(p, ROOT) not in files:
                os.remove(p)
    for path, text in files.items():
        p = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old != text:
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
    for p in problems:
        print("fault:", p)
    print(f"built {len(files)} pages")
    return 1 if problems else 0


def cmd_check(args) -> int:
    hb = Handbook(handbook_dir(args.handbook))
    c = Checker(hb, Data()).run()
    for w in c.warnings:
        print("warning:", w)
    for f in c.faults:
        print("fault:", f)
    print(f"{len(c.faults)} faults, {len(c.warnings)} warnings")
    return 1 if c.faults else 0


def cmd_stats(args) -> int:
    hb, data, m, files = generate(handbook_dir(args.handbook))
    print(f"volumes {len(hb.order)}  written {len(hb.written)}  chapters {sum(len(w['chapters']) for w in hb.written.values())}")
    print(f"works cited {sum(1 for k in m.works if m.work_volumes.get(k))}  free {sum(1 for k in m.works if m.work_volumes.get(k) and m.works[k].get('open'))}  extra {len(m.extra_keys)}")
    print(f"courses {len(m.courses)}  person records {len(m.person_records)}  people on page {len(m.people_on_page())}  resources {len(m.resources)}")
    print(f"pages {len(files)}")
    print("shelf  volumes  works  courses")
    for letter in hb.shelves:
        codes = [c for c in hb.order if hb.volumes[c]["shelf"] == letter]
        nw = len({k for c in codes for k in m.volume_works.get(c, [])})
        nc = len({c["id"] for code in codes for c in m.course_by_volume.get(code, [])})
        print(f"{letter:5}  {len(codes):7}  {nw:5}  {nc:7}")
    return 0


def fetch_status(url: str) -> tuple[str, int | str]:
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return url, r.status
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 405, 404, 429, 501):
                continue
            return url, e.code
        except Exception as e:  # DNS, TLS, timeout
            if method == "HEAD":
                continue
            return url, type(e).__name__
    return url, "unknown"


def cmd_links(args) -> int:
    data = Data()
    urls: dict[str, str] = {}
    for f, c in data.courses:
        urls[c.get("url", "")] = f"{f}:{c.get('id')}"
    for f, p in data.people:
        for k, u in (p.get("links") or {}).items():
            urls[u] = f"{f}:{p.get('id')}.{k}"
    for f, w in data.works:
        if w.get("url"):
            urls[w["url"]] = f"{f}:{w.get('key')}"
        if w.get("doi"):
            urls[f"https://doi.org/{w['doi']}"] = f"{f}:{w.get('key')}"
    for f, r in data.resources:
        urls[r.get("url", "")] = f"{f}:{r.get('id')}"
    if args.all:
        hb = Handbook(handbook_dir(args.handbook))
        for k, r in hb.refs.items():
            if r.get("url"):
                urls.setdefault(r["url"], f"handbook refs/{k}.yaml")
    urls.pop("", None)
    os.makedirs(CACHE, exist_ok=True)
    cache_path = os.path.join(CACHE, "links.json")
    cache = json.load(open(cache_path)) if os.path.exists(cache_path) else {}
    now = dt.datetime.now(dt.UTC)
    todo = []
    for u in urls:
        c = cache.get(u)
        if c and isinstance(c.get("status"), int) and c["status"] < 400 and (now - dt.datetime.fromisoformat(c["at"])).days < 7:
            continue
        todo.append(u)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for u, st in ex.map(fetch_status, todo):
            cache[u] = {"status": st, "at": now.isoformat()}
    json.dump(cache, open(cache_path, "w"), indent=1, sort_keys=True)
    dead, soft = [], []
    for u, where in sorted(urls.items(), key=lambda kv: kv[1]):
        st = cache[u]["status"]
        if isinstance(st, int) and st < 400:
            continue
        line = f"{where}: {u} ({st})"
        (soft if st in (401, 403, 429) else dead).append(line)
    for s in soft:
        print("warning:", s)
    for d in dead:
        print("dead:", d, f"- try https://web.archive.org/web/{d.split(': ', 1)[1].split(' (')[0]}")
    print(f"{len(urls)} links, {len(dead)} dead, {len(soft)} blocked")
    if args.report:
        write_link_report(args.report, now, len(urls), dead, soft)
    return 1 if dead else 0


def write_link_report(path: str, now: dt.datetime, total: int, dead: list[str], soft: list[str]):
    """The body of the issue that the weekly link check opens."""
    day = now.strftime("%Y-%m-%d")
    L = [f"The link check of {day} opened {total} links. {plural(len(dead), 'link')} did not open, and {plural(len(soft), 'site')} refused the automated check.", ""]
    if dead:
        L += ["## Dead links", "", "Find the new address of each page, or use the copy in the Internet Archive. Then change the record and its `checked` date in a pull request.", ""]
        for d in dead:
            where, rest = d.split(": ", 1)
            url, status = rest.rsplit(" (", 1)
            L.append(f"- [ ] `{where}`: {url} ({status} [archive](https://web.archive.org/web/{url})")
        L.append("")
    if soft:
        L += ["## Blocked by the site", "", "These sites refused the automated check with 401, 403 or 429. They can still open in a browser. Open each one by hand when you have time.", ""]
        for x in soft:
            where, rest = x.split(": ", 1)
            L.append(f"- `{where}`: {rest}")
        L.append("")
    L.append("This issue was written by the link check workflow.")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def cmd_sync(args) -> int:
    dest = os.path.join(CACHE, "handbook")
    url = f"https://github.com/{HANDBOOK_REPO}.git"
    if not os.path.exists(os.path.join(dest, ".git")):
        os.makedirs(CACHE, exist_ok=True)
        # only the data files: the figures of the handbook are large
        subprocess.run(["git", "clone", "--quiet", "--depth", "1", "--filter=blob:none", "--no-checkout", "--branch", args.ref, url, dest], check=True)
        subprocess.run(["git", "-C", dest, "sparse-checkout", "set", "--no-cone", *SPARSE], check=True)
        subprocess.run(["git", "-C", dest, "checkout", "--quiet", args.ref], check=True)
    else:
        subprocess.run(["git", "-C", dest, "fetch", "--quiet", "--depth", "1", "origin", args.ref], check=True)
        subprocess.run(["git", "-C", dest, "checkout", "--quiet", "--force", "FETCH_HEAD"], check=True)
    commit = subprocess.run(["git", "-C", dest, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    date = subprocess.run(["git", "-C", dest, "log", "-1", "--format=%cI"], capture_output=True, text=True, check=True).stdout.strip()
    headers = {"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"}
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        headers["Authorization"] = f"Bearer {tok}"
    req = urllib.request.Request(f"https://api.github.com/repos/{HANDBOOK_REPO}/releases/latest", headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        rel = json.load(r)
    assets = sorted(a["name"] for a in rel.get("assets", []) if a["name"].endswith((".pdf", ".epub")))
    # the URL rules of the site must still hold
    hb = Handbook(dest)
    probes = []
    for status in ("released", "writing"):
        code = next((c for c in hb.order if hb.volumes[c].get("status") == status and hb.written.get(c, {}).get("chapters")), None)
        if code:
            ch = hb.written[code]["chapters"][0]["slug"]
            probes += [f"{SITE}/read/{code.lower()}/", f"{SITE}/read/{code.lower()}/{ch}/"]
    for u in probes:
        _, st = fetch_status(u)
        if not (isinstance(st, int) and st < 400):
            die(f"the site answers {st} for {u}: the URL rules changed; fix the generator first")
    lock = {
        "repo": HANDBOOK_REPO,
        "commit": commit,
        "date": dt.datetime.fromisoformat(date).astimezone(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "release": rel.get("tag_name", ""),
        "assets": assets,
    }
    with open(os.path.join(DATA, "handbook.lock"), "w", encoding="utf-8") as f:
        f.write("# Written by `awesome.py sync`. The build reads the handbook at this commit.\n")
        yaml.safe_dump(lock, f, sort_keys=False, allow_unicode=True, width=1000)
    print(f"handbook {commit[:7]} ({lock['date']}), release {lock['release']}, {len(assets)} assets")
    args.handbook = dest
    args.check = False
    return cmd_build(args)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--handbook")
    b.add_argument("--check", action="store_true")
    c = sub.add_parser("check")
    c.add_argument("--handbook")
    s = sub.add_parser("stats")
    s.add_argument("--handbook")
    l = sub.add_parser("links")
    l.add_argument("--all", action="store_true")
    l.add_argument("--handbook")
    l.add_argument("--report", help="write a Markdown report for the issue of the weekly check")
    y = sub.add_parser("sync")
    y.add_argument("--ref", default="main")
    args = ap.parse_args()
    return {"build": cmd_build, "check": cmd_check, "stats": cmd_stats, "links": cmd_links, "sync": cmd_sync}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
