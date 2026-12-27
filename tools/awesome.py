#!/usr/bin/env python3
"""Build and check awesome-math3 from the data of math3-handbook.

Usage:
  uv run tools/awesome.py build [--handbook DIR] [--check]
  uv run tools/awesome.py check [--handbook DIR]
  uv run tools/awesome.py stats [--handbook DIR]
  uv run tools/awesome.py links [--all] [--handbook DIR]
  uv run tools/awesome.py sync [--ref main]

The build writes the English pages at the root and the Vietnamese pages in vi/.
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
import posixpath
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
LANGS = ["en", "vi"]
# the folder of the pages of each language, and the suffix of its PDF and EPUB in the release
LANG_ROOT = {"en": "", "vi": "vi/"}
LANG_ASSET = {"en": "", "vi": "-vi"}
# the other edition of a page: English links to Vietnamese, Vietnamese links back to English
OTHER_LANG = {"en": "vi", "vi": "en"}
BASE_DIRS = ["shelves", "volumes", "topics"]
GENERATED_DIRS = BASE_DIRS + ["vi"] + [f"vi/{d}" for d in BASE_DIRS]
USER_AGENT = f"awesome-math3-linkcheck/1.0 (+{LIST_REPO})"
SPARSE = [
    "/roadmap.yaml",
    "/docs/plan/roadmap/",
    "/content/*/volume.yaml",
    "/content/*/*/chapter.yaml",
    "/refs/",
    "/concepts/",
    "/style/banned.yaml",
    "/i18n/vi/*/volume.yaml",
    "/i18n/vi/*/*/chapter.yaml",
]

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

COURSE_MATERIALS = {"video", "notes", "problems", "solutions", "exams", "book", "code"}
RESOURCE_GROUPS = ["search", "reference", "questions", "history", "formal", "software", "texts", "courses"]
PERSON_LINK_ORDER = ["homepage", "mactutor", "institution", "wikipedia", "blog", "genealogy", "orcid"]

# The fixed words of the pages, one table for each language. The keys of all languages are the same
# (the check of the data compares them). A value with {name} is filled with str.format; a pair is the
# singular and the plural form. The Vietnamese words follow the handbook: "tập" for a volume and
# "kệ sách" for a shelf (the site and the strings of math3-agent), "Chương" for a chapter, the levels
# and the shelves of mhb/i18n/vi/strings.yaml, and the terms of docs/vi-terms-audit.md ("tôpô").
STRINGS: dict[str, dict] = {
    "en": {
        "level": {
            "elementary": "Elementary school",
            "middle": "Middle school",
            "high": "High school",
            "undergraduate": "Undergraduate",
            "graduate": "Graduate",
            "research": "Research",
        },
        "status": {"released": "released", "writing": "being written", "planned": "planned"},
        "kind": KIND,
        "material": {m: m for m in COURSE_MATERIALS},
        "resource_group": {
            "search": "Search the literature",
            "reference": "Reference works and databases",
            "questions": "Ask questions",
            "history": "History",
            "formal": "Formal mathematics",
            "software": "Software",
            "texts": "Open textbooks",
            "courses": "Open courses",
        },
        # the names of the shelves come from roadmap.yaml in English
        "shelf": {},
        "read": {
            "online": "Read online",
            "online_en": "Read online",
            "pdf": "PDF",
            "epub": "EPUB",
            "pdf_other": "PDF in Vietnamese",
            "epub_other": "EPUB in Vietnamese",
        },
        "read_short": {"online": "online", "online_en": "online"},
        "read_note": {
            "online": "The handbook volume on the website, chapter by chapter.",
            "online_en": "The handbook volume on the website, chapter by chapter.",
            "pdf": "The handbook volume as one PDF, from the latest release.",
            "epub": "The handbook volume as an e-book, from the latest release.",
            "pdf_other": "The Vietnamese edition as one PDF.",
            "epub_other": "The Vietnamese edition as an e-book.",
        },
        "edition": "This page in Vietnamese: [Tiếng Việt]({link}).",
        "number_sep": ",",
        "and": "{a} and {b}",
        "and_others": "{a}, {b} and others",
        "free": "(free)",
        "free_sentence": "Free.",
        "more": "{shown} and {n} more",
        "cited_in": "Cited in {shown}.",
        "course_for": "For {shown}.",
        "years": "{born} to {died}",
        "born": "born {born}",
        "person_volumes": "Volumes: {shown}.",
        "person_works": "Cited works: {n}.",
        "person_mactutor": "Cited through the MacTutor biography.",
        "person_cited": "Cited in the handbook.",
        "level_year": "{level}, year {year}",
        "level_grade": "{level}, grade {grade}",
        "level_grades": "{level}, grades {first} to {last}",
        "n_volumes": ("{n} volume", "{n} volumes"),
        "n_works": ("{n} work", "{n} works"),
        "n_courses": ("{n} course", "{n} courses"),
        "n_pages": "{n} pages",
        "footer": "Generated from {source} at commit `{commit}`{day}{release}. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.",
        "footer_day": ", {day} {month} {year}",
        "footer_release": ", release {release}",
        "months": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
        "readme.title": "Awesome Math 3.0 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "readme.tagline": "> Courses, books, papers, notes and people for learning mathematics alone, from counting to research, in the order of the [Math 3.0 handbook](https://math3.tamnd.com).",
        "readme.intro": (
            "The list follows the map of Math 3.0: ten shelves, six levels and {nvol} volumes, each with the volumes it needs. "
            "For the {nrel} released volumes and the volumes being written, it lists the sources of each of their {nch} chapters: "
            "{nworks} books, papers and notes, {nfree} of them free, each with one sentence that says what it gives you. "
            "Courses, people and general resources are added by hand, and every link is checked."
        ),
        "readme.contents": "Contents",
        "readme.how": "How to use this list",
        "readme.paths": "Reading paths",
        "readme.across": "Across the shelves",
        "readme.resources": "General resources",
        "readme.contributing": "Contributing",
        "readme.how_text": [
            "First, pick the reading path below that fits your goal, or the volume you want to reach. Skip a volume whose subject you know. Each volume page says what it needs.",
            'Then open the volume page. It links the handbook volume, then the books, papers, courses and people for each chapter. Read the handbook volume, and keep one of the books under "Start here" open for a second view.',
            "Use a course for practice. The courses give lectures, problem sets and exams with solutions.",
        ],
        "readme.paths_text": "Each path is the list of volumes that a reader needs for a goal, in an order where each volume comes after the volumes it needs. Paths 1 to 13 assume path 0, or the same school knowledge.",
        "readme.path_line": "- [{reader}]({link}) - {volumes}, about {pages} pages, ending at {goals}.",
        "readme.shelf_text": "{intro} The [shelf page]({link}) has the most cited books, the people and the courses of the shelf.",
        "readme.shelf_intro": True,
        "readme.across_items": [
            ("books", "Books", "Every book that the handbook cites, by shelf, the most cited first."),
            ("free", "Free works", "Every cited work that you can read for free, by shelf."),
            ("recent", "Recent results", "Papers, preprints and reports from 2020 on, by shelf, with the ones that are not refereed marked."),
            ("history", "History", "Biographies and histories from the MacTutor archive, by shelf."),
            ("people", "People", "The mathematicians behind each shelf, with their cited works."),
            ("courses", "Courses", "Open university courses, by shelf and level."),
        ],
        "readme.resources_more": "The full list is on the [resources page]({link}).",
        "readme.resources_none": "The [resources page]({link}) lists search engines, reference works, question sites, formal mathematics and software.",
        "readme.contributing_text": [
            "Additions are welcome. Read the [contributing guide]({guide}) first: each entry is a record in `data/`, its link must be opened and checked, and the pages are generated. The structure and the references come from [math3-handbook](https://github.com/tamnd/math3-handbook); a change to them goes there.",
            "The list and its data are under [CC0 1.0]({license}). The tools are under the [MIT license]({license_code}).",
        ],
        "line.needs": "needs {codes}",
        "line.read": "Read: {links}.",
        "shelf.volumes": "Volumes",
        "shelf.books": "Most cited books",
        "shelf.books_text": "The books that the chapters of this shelf cite most often.",
        "shelf.courses": "Courses",
        "shelf.resources": "Resources",
        "shelf.resources_text": "The general resources that are most useful for this shelf. All resources are on the [resources page]({link}).",
        "shelf.people": "People",
        "shelf.people_text": "The people of this shelf are on the [people page]({link}).",
        "vol.status": "{level}. Status: {status}.",
        "vol.status_size": "{level}. Status: {status}. Size: {size}.",
        "vol.written": "{n} of {total} chapters written.",
        "vol.read": "Read it",
        "vol.before_after": "Before and after",
        "vol.read_first": "Read first: {links}.",
        "vol.read_next": "Read next: {links}.",
        "vol.why": "Why read it",
        "vol.milestone": "**Milestone.** {text}",
        "vol.start": "Start here",
        "vol.start_text": "The books that most chapters of this volume cite.",
        "vol.chapters": "Chapters",
        "vol.chapter": "{n}. {title}",
        "vol.chapter_online": "[Read the chapter online]({link}).",
        "vol.chapter_online_en": "[Read the chapter online]({link}).",
        "vol.key_ideas": "Key ideas: {shown}.",
        "vol.more_ideas": "{shown} and {n} more",
        "vol.plan_chapters": "Chapters in the plan",
        "vol.more_works": "More works",
        "vol.more_works_text": "Works that the handbook does not cite yet, chosen for this volume.",
        "vol.plan_sources": "Sources in the plan",
        "vol.courses": "Courses",
        "vol.people": "People",
        "vol.people_text": "The people whose works this volume cites most, and the people chosen for it.",
        "vol.recent": "Recent results",
        "vol.recent_text": "Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.",
        "vol.plan_recent": "Recent research in the plan",
        "vol.formal": "Formal mathematics",
        "vol.formal_text": "Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:",
        "paths.title": "Reading paths",
        "paths.intro": "A reading path is the list of volumes that one kind of reader needs, in an order where each volume comes after the volumes it needs. Drop a volume whose subject you know. The paths come from the roadmap of the handbook.",
        "paths.head": "For: {reader}. Goals: {goals}. {volumes}, about {pages} pages.",
        "paths.item": "{i}. {link}, {status}.",
        "books.title": "Books",
        "books.intro": "The {n} books that the handbook cites, each under the shelf of the first volume that cites it, the most cited first.",
        "books.count": "{n} books.",
        "free.title": "Free works",
        "free.intro": "The {n} cited works that you can read for free: books with a free edition from the author or the publisher, open access papers, lecture notes and web pages.",
        "free.count": "{n} free works.",
        "recent.title": "Recent results",
        "recent.intro": "The {n} cited papers, preprints and reports from 2020 on, the newest first. A note that says the work is not refereed means that no journal has yet checked it; read it with care.",
        "recent.count": "{n} works.",
        "history.title": "History",
        "history.intro": "Biographies and histories from the [MacTutor History of Mathematics Archive](https://mathshistory.st-andrews.ac.uk/) of the University of St Andrews that the handbook cites, by shelf.",
        "people.title": "People",
        "people.intro": "The mathematicians behind each shelf: the people that the handbook cites in at least three works, the people with a MacTutor biography in the handbook, and the people chosen by hand. Each person is under the shelf where most of their cited work is. A link goes to the person's own page or to their MacTutor biography.",
        "people.organizations": "Organizations",
        "courses.title": "Courses",
        "courses.intro": "University courses with open materials: lecture notes, videos, problem sets and exams. Each course says which volumes it covers. Every link was opened and checked on the date in its record.",
        "courses.none": "The courses are being added. See the [contributing guide]({guide}) to add one.",
        "resources.title": "General resources",
        "resources.intro": "Places to search, look up, ask and compute, for all of mathematics.",
        "resources.none": "The resources are being added.",
    },
    "vi": {
        "level": {
            "elementary": "Tiểu học",
            "middle": "Trung học cơ sở",
            "high": "Trung học phổ thông",
            "undergraduate": "Đại học",
            "graduate": "Sau đại học",
            "research": "Nghiên cứu",
        },
        "status": {"released": "đã phát hành", "writing": "đang viết", "planned": "đã lên kế hoạch"},
        "kind": {
            "book": "sách",
            "article": "bài báo",
            "inproceedings": "bài báo hội nghị",
            "incollection": "chương sách",
            "chapter": "chương sách",
            "report": "báo cáo",
            "preprint": "bản thảo",
            "thesis": "luận án",
            "notes": "bài giảng",
            "web": "trang web",
            "software": "phần mềm",
        },
        "material": {
            "video": "video",
            "notes": "bài giảng",
            "problems": "bài tập",
            "solutions": "lời giải",
            "exams": "đề thi",
            "book": "sách",
            "code": "mã nguồn",
        },
        "resource_group": {
            "search": "Tìm tài liệu",
            "reference": "Tài liệu tra cứu và cơ sở dữ liệu",
            "questions": "Đặt câu hỏi",
            "history": "Lịch sử",
            "formal": "Toán học hình thức",
            "software": "Phần mềm",
            "texts": "Sách giáo khoa mở",
            "courses": "Khóa học mở",
        },
        "shelf": {
            "S": "Trường phổ thông",
            "F": "Nền tảng",
            "A": "Đại số",
            "N": "Giải tích",
            "G": "Hình học và tôpô",
            "T": "Lý thuyết số",
            "D": "Toán rời rạc",
            "P": "Xác suất và thống kê",
            "C": "Tính toán và ứng dụng",
            "X": "Hướng nghiên cứu mới",
        },
        "read": {
            "online": "Đọc trực tuyến",
            "online_en": "Đọc trực tuyến bằng tiếng Anh",
            "pdf": "PDF",
            "epub": "EPUB",
            "pdf_other": "PDF tiếng Anh",
            "epub_other": "EPUB tiếng Anh",
        },
        "read_short": {"online": "trực tuyến", "online_en": "trực tuyến (tiếng Anh)"},
        "read_note": {
            "online": "Tập sách trên trang web, theo từng chương.",
            "online_en": "Tập sách trên trang web, theo từng chương. Trang web chưa có tập này bằng tiếng Việt.",
            "pdf": "Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.",
            "epub": "Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.",
            "pdf_other": "Bản tiếng Anh trong một tệp PDF.",
            "epub_other": "Bản tiếng Anh dưới dạng sách điện tử.",
        },
        "edition": "Trang này bằng tiếng Anh: [English]({link}).",
        "number_sep": "",
        "and": "{a} và {b}",
        "and_others": "{a}, {b} và cs.",
        "free": "(miễn phí)",
        "free_sentence": "Miễn phí.",
        "more": "{shown} và {n} tập khác",
        "cited_in": "Được trích dẫn trong {shown}.",
        "course_for": "Dùng cho {shown}.",
        "years": "{born} đến {died}",
        "born": "sinh năm {born}",
        "person_volumes": "Các tập: {shown}.",
        "person_works": "Số công trình được trích dẫn: {n}.",
        "person_mactutor": "Được trích dẫn qua tiểu sử trên MacTutor.",
        "person_cited": "Được trích dẫn trong bộ sách.",
        "level_year": "{level}, năm {year}",
        "level_grade": "{level}, lớp {grade}",
        "level_grades": "{level}, lớp {first} đến {last}",
        "n_volumes": "{n} tập",
        "n_works": "{n} tài liệu",
        "n_courses": "{n} khóa học",
        "n_pages": "{n} trang",
        "footer": "Được tạo từ {source} tại commit `{commit}`{day}{release}. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.",
        "footer_day": ", ngày {day} tháng {month} năm {year}",
        "footer_release": ", bản phát hành {release}",
        "months": [str(i) for i in range(1, 13)],
        "readme.title": "Awesome Math 3.0 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "readme.tagline": "> Khóa học, sách, bài báo, bài giảng và các nhà toán học cho người tự học toán, từ đếm số đến nghiên cứu, theo thứ tự của [bộ sách Math 3.0](https://math3.tamnd.com/vi/).",
        "readme.intro": (
            "Danh sách đi theo bản đồ của Math 3.0: mười kệ sách, sáu cấp độ và {nvol} tập, mỗi tập kèm các tập mà nó cần. "
            "Với {nrel} tập đã phát hành và các tập đang viết, danh sách nêu các nguồn của từng chương trong {nch} chương của chúng: "
            "{nworks} sách, bài báo và bài giảng, trong đó {nfree} tài liệu miễn phí, mỗi tài liệu có một câu cho biết nó mang lại gì cho bạn. "
            "Khóa học, các nhà toán học và tài nguyên chung được thêm bằng tay, và mọi liên kết đều được kiểm tra. "
            "Các ghi chú về tài liệu, khóa học và các nhà toán học vẫn bằng tiếng Anh."
        ),
        "readme.contents": "Mục lục",
        "readme.how": "Cách dùng danh sách này",
        "readme.paths": "Lộ trình đọc",
        "readme.across": "Trên mọi kệ sách",
        "readme.resources": "Tài nguyên chung",
        "readme.contributing": "Đóng góp",
        "readme.how_text": [
            "Trước hết, hãy chọn một lộ trình đọc ở dưới hợp với mục tiêu của bạn, hoặc chọn tập mà bạn muốn đạt tới. Hãy bỏ qua một tập nếu bạn đã biết nội dung của nó. Trang của mỗi tập cho biết tập đó cần gì.",
            "Sau đó hãy mở trang của tập. Trang này dẫn đến tập sách, rồi đến các sách, bài báo, khóa học và các nhà toán học của từng chương. Hãy đọc tập sách, và mở thêm một cuốn trong mục “Bắt đầu từ đây” để có một cách nhìn thứ hai.",
            "Hãy dùng một khóa học để luyện tập. Các khóa học có bài giảng, bài tập và đề thi kèm lời giải.",
        ],
        "readme.paths_text": "Mỗi lộ trình là danh sách các tập mà một người đọc cần cho một mục tiêu, theo một thứ tự trong đó mỗi tập đứng sau các tập mà nó cần. Các lộ trình 1 đến 13 giả định lộ trình 0, hoặc cùng kiến thức phổ thông như vậy. Tên của các lộ trình vẫn bằng tiếng Anh.",
        "readme.path_line": "- [{reader}]({link}) - {volumes}, khoảng {pages} trang, kết thúc ở {goals}.",
        "readme.shelf_text": "[Trang kệ sách]({link}) có các sách được trích dẫn nhiều nhất, các nhà toán học và các khóa học của kệ này.",
        "readme.shelf_intro": False,
        "readme.across_items": [
            ("books", "Sách", "Mọi cuốn sách mà bộ sách trích dẫn, theo kệ sách, cuốn được trích dẫn nhiều nhất đứng trước."),
            ("free", "Tài liệu miễn phí", "Mọi tài liệu được trích dẫn mà bạn đọc được miễn phí, theo kệ sách."),
            ("recent", "Kết quả gần đây", "Bài báo, bản thảo và báo cáo từ năm 2020, theo kệ sách, có đánh dấu những tài liệu chưa được bình duyệt."),
            ("history", "Lịch sử", "Tiểu sử và lịch sử từ kho lưu trữ MacTutor, theo kệ sách."),
            ("people", "Các nhà toán học", "Những nhà toán học đứng sau mỗi kệ sách, cùng các công trình được trích dẫn của họ."),
            ("courses", "Khóa học", "Các khóa học đại học mở, theo kệ sách và cấp độ."),
        ],
        "readme.resources_more": "Danh sách đầy đủ có ở [trang tài nguyên]({link}).",
        "readme.resources_none": "[Trang tài nguyên]({link}) liệt kê các công cụ tìm kiếm, tài liệu tra cứu, trang hỏi đáp, toán học hình thức và phần mềm.",
        "readme.contributing_text": [
            "Mọi đóng góp đều được hoan nghênh. Hãy đọc [hướng dẫn đóng góp]({guide}) trước: mỗi mục là một bản ghi trong `data/`, liên kết của nó phải được mở và kiểm tra, và các trang được sinh tự động. Cấu trúc và tài liệu tham khảo đến từ [math3-handbook](https://github.com/tamnd/math3-handbook); mọi thay đổi về chúng được gửi tới đó. Hướng dẫn đóng góp viết bằng tiếng Anh.",
            "Danh sách và dữ liệu của nó theo giấy phép [CC0 1.0]({license}). Các công cụ theo [giấy phép MIT]({license_code}).",
        ],
        "line.needs": "cần {codes}",
        "line.read": "Đọc: {links}.",
        "shelf.volumes": "Các tập",
        "shelf.books": "Sách được trích dẫn nhiều nhất",
        "shelf.books_text": "Những cuốn sách mà các chương của kệ này trích dẫn nhiều nhất.",
        "shelf.courses": "Khóa học",
        "shelf.resources": "Tài nguyên",
        "shelf.resources_text": "Những tài nguyên chung có ích nhất cho kệ này. Mọi tài nguyên có ở [trang tài nguyên]({link}).",
        "shelf.people": "Các nhà toán học",
        "shelf.people_text": "Các nhà toán học của kệ này có ở [trang các nhà toán học]({link}).",
        "vol.status": "{level}. Trạng thái: {status}.",
        "vol.status_size": "{level}. Trạng thái: {status}. Độ dài: {size}.",
        "vol.written": "Đã viết {n} trong số {total} chương.",
        "vol.read": "Đọc tập này",
        "vol.before_after": "Trước và sau",
        "vol.read_first": "Đọc trước: {links}.",
        "vol.read_next": "Đọc tiếp: {links}.",
        "vol.why": "Vì sao nên đọc",
        "vol.milestone": "**Cột mốc.** {text}",
        "vol.start": "Bắt đầu từ đây",
        "vol.start_text": "Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.",
        "vol.chapters": "Các chương",
        "vol.chapter": "Chương {n}. {title}",
        "vol.chapter_online": "[Đọc chương này trực tuyến]({link}).",
        "vol.chapter_online_en": "[Đọc chương này trực tuyến bằng tiếng Anh]({link}).",
        "vol.key_ideas": "Khái niệm chính: {shown}.",
        "vol.more_ideas": "{shown} và {n} khái niệm khác",
        "vol.plan_chapters": "Các chương trong kế hoạch",
        "vol.more_works": "Thêm tài liệu",
        "vol.more_works_text": "Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.",
        "vol.plan_sources": "Nguồn trong kế hoạch",
        "vol.courses": "Khóa học",
        "vol.people": "Các nhà toán học",
        "vol.people_text": "Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.",
        "vol.recent": "Kết quả gần đây",
        "vol.recent_text": "Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.",
        "vol.plan_recent": "Nghiên cứu gần đây trong kế hoạch",
        "vol.formal": "Toán học hình thức",
        "vol.formal_text": "Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:",
        "paths.title": "Lộ trình đọc",
        "paths.intro": "Một lộ trình đọc là danh sách các tập mà một kiểu người đọc cần, theo một thứ tự trong đó mỗi tập đứng sau các tập mà nó cần. Hãy bỏ qua một tập nếu bạn đã biết nội dung của nó. Các lộ trình lấy từ bản kế hoạch của bộ sách, và tên cùng ghi chú của chúng vẫn bằng tiếng Anh.",
        "paths.head": "Dành cho: {reader}. Mục tiêu: {goals}. {volumes}, khoảng {pages} trang.",
        "paths.item": "{i}. {link}, {status}.",
        "books.title": "Sách",
        "books.intro": "Bộ sách trích dẫn {n} cuốn sách. Mỗi cuốn nằm dưới kệ sách của tập đầu tiên trích dẫn nó, và cuốn được trích dẫn nhiều nhất đứng trước.",
        "books.count": "{n} cuốn sách.",
        "free.title": "Tài liệu miễn phí",
        "free.intro": "{n} tài liệu được trích dẫn mà bạn đọc được miễn phí: sách có bản miễn phí của tác giả hoặc nhà xuất bản, bài báo truy cập mở, bài giảng và trang web.",
        "free.count": "{n} tài liệu miễn phí.",
        "recent.title": "Kết quả gần đây",
        "recent.intro": "{n} bài báo, bản thảo và báo cáo được trích dẫn từ năm 2020, mới nhất đứng trước. Ghi chú “Not refereed” nghĩa là chưa có tạp chí nào kiểm tra tài liệu đó; hãy đọc nó cẩn thận.",
        "recent.count": "{n} tài liệu.",
        "history.title": "Lịch sử",
        "history.intro": "Tiểu sử và lịch sử từ [Kho lưu trữ Lịch sử Toán học MacTutor](https://mathshistory.st-andrews.ac.uk/) của Đại học St Andrews mà bộ sách trích dẫn, theo kệ sách.",
        "people.title": "Các nhà toán học",
        "people.intro": "Những nhà toán học đứng sau mỗi kệ sách: những người mà bộ sách trích dẫn trong ít nhất ba công trình, những người có tiểu sử MacTutor trong bộ sách, và những người được chọn bằng tay. Mỗi người nằm dưới kệ sách có nhiều công trình được trích dẫn nhất của họ. Một liên kết dẫn đến trang riêng của người đó hoặc đến tiểu sử MacTutor của họ.",
        "people.organizations": "Tổ chức",
        "courses.title": "Khóa học",
        "courses.intro": "Các khóa học đại học có tài liệu mở: bài giảng, video, bài tập và đề thi. Mỗi khóa học cho biết nó dùng cho những tập nào. Mọi liên kết đã được mở và kiểm tra vào ngày ghi trong bản ghi của nó.",
        "courses.none": "Các khóa học đang được bổ sung. Xem [hướng dẫn đóng góp]({guide}) để thêm một khóa học.",
        "resources.title": "Tài nguyên chung",
        "resources.intro": "Những nơi để tìm kiếm, tra cứu, đặt câu hỏi và tính toán, cho mọi ngành toán học.",
        "resources.none": "Các tài nguyên đang được bổ sung.",
    },
}


def tr(lang: str, key: str, **kw) -> str:
    """A fixed string of a language, filled with the values in kw. A pair picks the form for kw["n"]."""
    s = STRINGS[lang][key]
    if isinstance(s, tuple):
        s = s[0] if kw.get("n") == 1 else s[1]
    return s.format(**kw) if kw else s


def num(lang: str, n: int) -> str:
    """A count in the prose: 5,921 in English; 5921 in Vietnamese, as the handbook writes it."""
    return f"{n:,}".replace(",", STRINGS[lang]["number_sep"])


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


def join_names(names: list[str], short: bool = True, lang: str = "en") -> str:
    names = [n for n in names if n]
    if not names:
        return ""
    if short and len(names) >= 3:
        return tr(lang, "and_others", a=names[0], b=names[1])
    if len(names) == 1:
        return names[0]
    return tr(lang, "and", a=", ".join(names[:-1]), b=names[-1])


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
        self._load_translations()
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
        # the terms in the other languages, where the registry has them: lang -> id -> term
        self.terms: dict[str, dict[str, str]] = {lang: {} for lang in LANGS}
        for f in sorted(glob.glob(os.path.join(self.root, "concepts/*.yaml"))):
            for c in load_yaml(f) or []:
                if isinstance(c, dict) and "id" in c:
                    t = c.get("term") or {}
                    self.concepts[c["id"]] = t.get("en") if isinstance(t, dict) else str(t)
                    if isinstance(t, dict):
                        for lang in LANGS:
                            if t.get(lang):
                                self.terms[lang][c["id"]] = str(t[lang])

    def _load_translations(self):
        """The translated titles: i18n/<lang>/<volume dir>/volume.yaml and the chapter.yaml files below it."""
        self.translated: dict[str, dict[str, dict]] = {lang: {} for lang in LANGS}
        for lang in LANGS[1:]:
            for code, wv in self.written.items():
                vdir = os.path.join(self.root, "i18n", lang, wv["dir"])
                vy = os.path.join(vdir, "volume.yaml")
                if not os.path.exists(vy):
                    continue
                v = load_yaml(vy) or {}
                chapters = {}
                for ch in wv["chapters"]:
                    cy = os.path.join(vdir, ch["folder"], "chapter.yaml")
                    if os.path.exists(cy):
                        c = load_yaml(cy) or {}
                        if c.get("title"):
                            chapters[ch["folder"]] = one_line(c["title"])
                self.translated[lang][code] = {"title": one_line(v.get("title")), "description": one_line(v.get("description")), "chapters": chapters}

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
        # curated volumes of each curated work; a curated key that the handbook also has keeps the handbook record
        self.extra_volumes: dict[str, set[str]] = {}
        for _, w in data.works:
            if "key" not in w:
                continue
            self.extra_volumes[w["key"]] = set(w.get("volumes") or [])
            if w["key"] not in hb.refs:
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
            vols = {v for v, _ in self.cited.get(k, [])} | self.extra_volumes.get(k, set())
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


def work_line(m: Model, key: str, show_volumes: bool = False, lang: str = "en") -> str:
    r = m.works[key]
    title = label(r.get("title", key)).strip('"')
    main, extra = work_link(r)
    head = f"[{title}]({main})" if main else f"**{title}**"
    parts = []
    names = join_names(authors_of(r), lang=lang)
    if names:
        parts.append(names)
    if r.get("year"):
        parts.append(str(r["year"]))
    kind = STRINGS[lang]["kind"].get(r.get("type"), r.get("type") or "work")
    if r.get("open"):
        kind += " " + tr(lang, "free")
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
            shown = tr(lang, "more", shown=shown, n=len(vols) - 6)
        desc += " " + tr(lang, "cited_in", shown=shown)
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


def vol_title(m: Model, code: str, lang: str = "en") -> str:
    """The title of a volume in a language: the translated volume.yaml where it exists, else English."""
    t = m.hb.translated.get(lang, {}).get(code, {}).get("title")
    return t or m.hb.volumes[code]["title"]


def chapter_title(m: Model, code: str, ch: dict, lang: str = "en") -> str:
    t = m.hb.translated.get(lang, {}).get(code, {}).get("chapters", {}).get(ch["folder"])
    return t or ch["title"]


def concept_term(m: Model, cid: str, lang: str = "en") -> str:
    """The term of a concept: the `vi` field of the registry for Vietnamese where it exists, else English."""
    return m.hb.terms.get(lang, {}).get(cid) or m.hb.concepts.get(cid) or cid.replace("-", " ")


def vol_title_link(m: Model, code: str, prefix: str = "../volumes/", lang: str = "en") -> str:
    return f"[{code} {label(vol_title(m, code, lang))}]({prefix}{vol_file(m, code)})"


def shelf_file(m: Model, letter: str) -> str:
    return f"{letter}-{anchor(m.hb.shelves[letter])}.md"


def shelf_name(m: Model, letter: str, lang: str = "en") -> str:
    return STRINGS[lang]["shelf"].get(letter) or m.hb.shelves[letter]


def level_text(v: dict, lang: str = "en") -> str:
    lv = STRINGS[lang]["level"].get(v["level"], v["level"])
    if v.get("year"):
        return tr(lang, "level_year", level=lv, year=v["year"])
    if v.get("grades"):
        g = v["grades"]
        return tr(lang, "level_grade", level=lv, grade=g[0]) if len(g) == 1 else tr(lang, "level_grades", level=lv, first=g[0], last=g[-1])
    return lv


def status_text(v: dict, lang: str = "en") -> str:
    return STRINGS[lang]["status"].get(v.get("status"), v.get("status", ""))


def site_root(lang: str) -> str:
    return SITE + "/" + LANG_ROOT[lang].rstrip("/") if LANG_ROOT[lang] else SITE


def online_url(m: Model, code: str, lang: str = "en", ch: dict | None = None) -> tuple[str, bool]:
    """The page of a volume or a chapter on the site, and whether it is in the language.

    The site serves a translated volume under /<lang>/read/<code>/ (for example /vi/read/a1/vectors/).
    The handbook has the volume in the language when it has i18n/<lang>/<dir>/volume.yaml, and the chapter
    when it has the chapter.yaml of the chapter there. Otherwise the link goes to the English page."""
    t = m.hb.translated.get(lang, {}).get(code) if lang != "en" else None
    ok = lang == "en" or (t is not None and (ch is None or ch["folder"] in t["chapters"]))
    root = site_root(lang) if ok else SITE
    path = f"/read/{code.lower()}/" + (f"{ch['slug']}/" if ch else "")
    return root + path, ok


def read_links(m: Model, code: str, lang: str = "en") -> list[tuple[str, str]]:
    """The links to the handbook volume, as (kind, URL): online, then the PDF and EPUB of the language, then of the other edition."""
    v = m.hb.volumes[code]
    out = []
    if v.get("status") in ("released", "writing") and code in m.hb.written:
        url, ok = online_url(m, code, lang)
        out.append(("online" if ok else "online_en", url))
        d = m.hb.written[code]["dir"]
        for suffix, other in ((LANG_ASSET[lang], ""), (LANG_ASSET[OTHER_LANG[lang]], "_other")):
            for ext in ("pdf", "epub"):
                name = f"{d}{suffix}.{ext}"
                if name in m.assets:
                    out.append((ext + other, f"{RELEASE_DOWNLOAD}/{name}"))
    return out


def course_line(c: dict, prefix: str = "../volumes/", m: Model | None = None, lang: str = "en") -> str:
    who = [c.get("institution", "")]
    if c.get("instructors"):
        who.append(join_names(c["instructors"], lang=lang))
    if c.get("term"):
        who.append(str(c["term"]))
    words = STRINGS[lang]["material"]
    mats = ", ".join(words.get(x, x) for x in sorted(c.get("materials") or []))
    if mats:
        who.append(mats)
    title = label(c["title"])
    if c.get("number"):
        title = f"{label(str(c['number']))} {title}"
    desc = ", ".join(x for x in who if x)
    if c.get("free"):
        desc += " " + tr(lang, "free")
    desc += ". " + sentence(c.get("note"))
    if m is not None and c.get("volumes"):
        desc += " " + tr(lang, "course_for", shown=", ".join(vol_ref(m, v, prefix) for v in c["volumes"]))
    return f"- [{title}]({c['url']}) - {desc}"


def person_years(rec: dict, lang: str = "en") -> str:
    if rec.get("born") and rec.get("died"):
        return tr(lang, "years", born=rec["born"], died=rec["died"])
    if rec.get("born"):
        return tr(lang, "born", born=rec["born"])
    return ""


def person_line(m: Model, pid: str, prefix: str = "../volumes/", lang: str = "en") -> str:
    name = m.person_name[pid]
    link = m.person_link(pid)
    head = f"[{label(name)}]({link})" if link else f"**{label(name)}**"
    rec = m.person_records.get(pid, {})
    parts = [x for x in (person_years(rec, lang), one_line(rec.get("field"))) if x]
    desc = (", ".join(parts) + ". ") if parts else ""
    if rec.get("note"):
        desc += sentence(rec["note"]) + " "
    nw = len(m.person_works.get(pid, []))
    vols = m.person_volumes.get(pid, [])
    if vols:
        shown = ", ".join(vol_ref(m, v, prefix) for v in vols[:8])
        if len(vols) > 8:
            shown = tr(lang, "more", shown=shown, n=len(vols) - 8)
        desc += tr(lang, "person_volumes", shown=shown)
    if nw:
        desc += " " + tr(lang, "person_works", n=nw)
    elif pid in m.mactutor and not rec:
        desc += " " + tr(lang, "person_mactutor")
    desc = desc.strip()
    if not desc:
        desc = tr(lang, "person_cited")
    desc = desc[0].upper() + desc[1:]
    return f"- {head} - {desc}"


def resource_line(r: dict, lang: str = "en") -> str:
    desc = sentence(r.get("note"))
    if r.get("free"):
        desc = tr(lang, "free_sentence") + " " + desc
    return f"- [{label(r['title'])}]({r['url']}) - {desc}"


# ---------------------------------------------------------------- pages


class Pages:
    """The pages of one edition. English pages are at the root, the pages of another language under its folder (vi/)."""

    def __init__(self, m: Model, lang: str = "en"):
        self.m = m
        self.hb = m.hb
        self.lang = lang
        self.files: dict[str, str] = {}
        # the root of the repository, seen from the README of the edition
        self.up = "../" * LANG_ROOT[lang].count("/")

    def t(self, key: str, **kw) -> str:
        return tr(self.lang, key, **kw)

    def num(self, n: int) -> str:
        return num(self.lang, n)

    def shelf_name(self, letter: str) -> str:
        return shelf_name(self.m, letter, self.lang)

    def level_name(self, lv: str) -> str:
        return STRINGS[self.lang]["level"][lv]

    def edition_line(self, path: str) -> str:
        """One line at the top of a page that links the same page in the other edition."""
        other = OTHER_LANG[self.lang]
        here = LANG_ROOT[self.lang] + path
        there = LANG_ROOT[other] + path
        return self.t("edition", link=posixpath.relpath(there, posixpath.dirname(here) or "."))

    def put(self, path: str, lines: list[str]):
        text = "\n".join(lines).rstrip() + "\n"
        text = re.sub(r"\n{3,}", "\n\n", text)
        self.files[LANG_ROOT[self.lang] + path] = text

    def footer(self, link: bool = True) -> list[str]:
        lock = self.m.data.lock
        commit = (lock.get("commit") or self.hb.head() or "unknown")[:7]
        when = lock.get("date", "")
        day = ""
        if when:
            try:
                d = dt.datetime.fromisoformat(str(when).replace("Z", "+00:00"))
                day = self.t("footer_day", day=d.day, month=STRINGS[self.lang]["months"][d.month - 1], year=d.year)
            except ValueError:
                day = ""
        rel = self.t("footer_release", release=lock["release"]) if lock.get("release") else ""
        source = f"[math3-handbook](https://github.com/{HANDBOOK_REPO})" if link else "math3-handbook"
        return ["", "---", "", self.t("footer", source=source, commit=commit, day=day, release=rel)]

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
        m, hb, lang = self.m, self.hb, self.lang
        nvol = len(hb.order)
        nrel = sum(1 for c in hb.order if hb.volumes[c].get("status") == "released")
        nch = sum(len(w["chapters"]) for w in hb.written.values())
        nworks = sum(1 for k in m.works if m.work_volumes.get(k))
        nfree = sum(1 for k in m.works if m.work_volumes.get(k) and m.works[k].get("open"))
        L = [
            "# " + self.t("readme.title"),
            "",
            self.edition_line("README.md"),
            "",
            self.t("readme.tagline"),
            "",
            self.t("readme.intro", nvol=nvol, nrel=nrel, nch=nch, nworks=self.num(nworks), nfree=self.num(nfree)),
            "",
            "## " + self.t("readme.contents"),
            "",
        ]
        for key in ("readme.how", "readme.paths"):
            L.append(f"- [{self.t(key)}](#{anchor(self.t(key))})")
        for letter in hb.shelves:
            name = self.shelf_name(letter)
            L.append(f"- [{name}](#{anchor(name)})")
        for key in ("readme.across", "readme.resources"):
            L.append(f"- [{self.t(key)}](#{anchor(self.t(key))})")
        L += ["", "## " + self.t("readme.how"), ""]
        for para in STRINGS[lang]["readme.how_text"]:
            L += [para, ""]
        L += ["## " + self.t("readme.paths"), "", self.t("readme.paths_text"), ""]
        for p in hb.paths:
            reader = p["reader"][0].upper() + p["reader"][1:]
            link = f"topics/paths.md#{anchor(path_heading(p))}"
            vols = self.t("n_volumes", n=len(p["codes"]))
            L.append(self.t("readme.path_line", reader=reader, link=link, volumes=vols, pages=self.num(p["pages"]), goals=", ".join(p["goals"])))
        for letter in hb.shelves:
            name = self.shelf_name(letter)
            L += ["", f"## {name}", ""]
            intro = hb.shelf_intro.get(letter, "") if STRINGS[lang]["readme.shelf_intro"] else ""
            first = re.split(r"(?<=\.) ", intro)[0] if intro else ""
            L.append(self.t("readme.shelf_text", intro=first, link=f"shelves/{shelf_file(m, letter)}").strip())
            codes = [c for c in hb.order if hb.volumes[c]["shelf"] == letter]
            for lv in hb.levels:
                group = [c for c in codes if hb.volumes[c]["level"] == lv]
                if not group:
                    continue
                L += ["", f"### {self.level_name(lv)} ({letter})", ""]
                for c in group:
                    L.append(self.volume_line(c, "volumes/", short=True))
        L += ["", "## " + self.t("readme.across"), ""]
        for page, title, text in STRINGS[lang]["readme.across_items"]:
            L.append(f"- [{title}](topics/{page}.md) - {text}")
        L += ["", "## " + self.t("readme.resources"), ""]
        if m.resources:
            for gid in RESOURCE_GROUPS:
                items = [r for r in m.resources if r.get("group") == gid]
                if items:
                    L += ["", f"### {STRINGS[lang]['resource_group'][gid]}", ""]
                    L += [resource_line(r, lang) for r in sorted(items, key=lambda r: r["title"].lower())]
            L += ["", self.t("readme.resources_more", link="topics/resources.md")]
        else:
            L.append(self.t("readme.resources_none", link="topics/resources.md"))
        L += ["", "## " + self.t("readme.contributing"), ""]
        for para in STRINGS[lang]["readme.contributing_text"]:
            L += [para.format(guide=self.up + "CONTRIBUTING.md", license=self.up + "LICENSE", license_code=self.up + "LICENSE-CODE"), ""]
        L += self.footer(link=False)
        if lang == "en":
            # awesome-lint asks for full URLs in the list items of the README
            L = [re.sub(r"\]\((?![a-z]+:|#)([^)]+)\)", lambda mm: f"]({BLOB}{mm.group(1)})", line) for line in L]
        self.put("README.md", L)

    def volume_line(self, code: str, prefix: str, short: bool = False) -> str:
        m, v, lang = self.m, self.hb.volumes[code], self.lang
        bits = [level_text(v, lang) + ", " + status_text(v, lang)]
        prereq = v.get("prerequisites") or []
        if prereq:
            bits.append(self.t("line.needs", codes=", ".join(prereq)))
        desc = "; ".join(bits) + "."
        links = read_links(m, code, lang)
        if short:
            links = [(k, u) for k, u in links if not k.endswith("_other")]
        names = STRINGS[lang]["read_short"] if short else {}
        shown = [f"[{names.get(k) or STRINGS[lang]['read'][k]}]({u})" for k, u in links]
        if shown:
            desc += " " + self.t("line.read", links=", ".join(shown))
        counts = []
        nw = len(m.volume_works.get(code, []))
        if nw:
            counts.append(self.t("n_works", n=nw))
        nc = len(m.course_by_volume.get(code, []))
        if nc:
            counts.append(self.t("n_courses", n=nc))
        if counts:
            t = ", ".join(counts)
            desc += " " + t[0].upper() + t[1:] + "."
        return f"- {vol_title_link(m, code, prefix, lang)} - {desc[0].upper() + desc[1:]}"

    # shelf page
    def shelf(self, letter: str):
        m, hb, lang = self.m, self.hb, self.lang
        name = self.shelf_name(letter)
        path = f"shelves/{shelf_file(m, letter)}"
        L = [f"# {name}", "", self.edition_line(path), "", f"[Awesome Math 3.0](../README.md) / {name}", ""]
        if hb.shelf_intro.get(letter):
            L += [hb.shelf_intro[letter], ""]
        codes = [c for c in hb.order if hb.volumes[c]["shelf"] == letter]
        L += ["## " + self.t("shelf.volumes"), ""]
        for lv in hb.levels:
            group = [c for c in codes if hb.volumes[c]["level"] == lv]
            if group:
                L += [f"### {self.level_name(lv)}", ""]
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
            L += ["## " + self.t("shelf.books"), "", self.t("shelf.books_text"), ""]
            L += [work_line(m, k, show_volumes=True, lang=lang) for k in top]
            L.append("")
        courses = [c for c in m.courses if any(m.shelf_of(v) == letter for v in c.get("volumes") or [])]
        if courses:
            L += ["## " + self.t("shelf.courses"), ""]
            for lv in hb.levels:
                group = [c for c in courses if c.get("level") == lv]
                if group:
                    L += [f"### {self.level_name(lv)}", ""]
                    L += [course_line(c, "../volumes/", m, lang) for c in sorted(group, key=lambda c: (c.get("institution", ""), c["title"]))]
                    L.append("")
        tools = sorted((r for r in m.resources if letter in (r.get("shelves") or [])), key=lambda r: label(r["title"]).lower())
        if tools:
            L += ["## " + self.t("shelf.resources"), "", self.t("shelf.resources_text", link="../topics/resources.md"), ""]
            L += [resource_line(r, lang) for r in tools] + [""]
        if any(m.person_shelves(p)[:1] == [letter] for p in m.people_on_page()):
            L += ["## " + self.t("shelf.people"), "", self.t("shelf.people_text", link=f"../topics/people.md#{anchor(name)}")]
        L += self.footer()
        self.put(path, L)

    # volume page
    def volume(self, code: str):
        m, hb, lang = self.m, self.hb, self.lang
        v = hb.volumes[code]
        shelf = self.shelf_name(v["shelf"])
        plan = hb.plans.get(code, {})
        written = hb.written.get(code)
        path = f"volumes/{vol_file(m, code)}"
        L = [
            f"# {code} {vol_title(m, code, lang)}",
            "",
            self.edition_line(path),
            "",
            f"[Awesome Math 3.0](../README.md) / [{shelf}](../shelves/{shelf_file(m, v['shelf'])}) / {code}",
            "",
        ]
        status = status_text(v, lang)
        size = self.t("n_pages", n=self.num(v["budget"])) if v.get("budget") else ""
        L.append(self.t("vol.status_size", level=level_text(v, lang), status=status, size=size) if size else self.t("vol.status", level=level_text(v, lang), status=status))
        if written and v.get("status") == "writing":
            L[-1] += " " + self.t("vol.written", n=len(written["chapters"]), total=written["planned_chapters"])
        L.append("")
        links = read_links(m, code, lang)
        if links:
            L += ["## " + self.t("vol.read"), ""]
            L += [f"- [{STRINGS[lang]['read'][k]}]({u}) - {STRINGS[lang]['read_note'][k]}" for k, u in links] + [""]
        pre = v.get("prerequisites") or []
        nb = m.needed_by.get(code, [])
        if pre or nb:
            L += ["## " + self.t("vol.before_after"), ""]
            if pre:
                L += [self.t("vol.read_first", links=", ".join(vol_title_link(m, c, lang=lang) for c in pre)), ""]
            if nb:
                L += [self.t("vol.read_next", links=", ".join(vol_title_link(m, c, lang=lang) for c in nb)), ""]
        # the translated volume.yaml can have a description: the paragraph "Why read it" in the language
        why = hb.translated.get(lang, {}).get(code, {}).get("description") or plan.get("Why read it")
        if why or plan.get("Milestone"):
            L += ["## " + self.t("vol.why"), ""]
            if why:
                L += [why, ""]
            if plan.get("Milestone"):
                L += [self.t("vol.milestone", text=plan["Milestone"]), ""]
        works = m.volume_works.get(code, [])
        books = [k for k in works if m.works[k].get("type") == "book"]
        if books:
            cnt = {k: sum(1 for vv, _ in m.cited.get(k, []) if vv == code) for k in books}
            start = sorted(books, key=lambda k: (-cnt[k], 0 if m.works[k].get("open") else 1, -int(m.works[k].get("year") or 0), k))[:5]
            if sum(1 for k in start if cnt[k] >= 2) >= 3:
                start = [k for k in start if cnt[k] >= 2]
            L += ["## " + self.t("vol.start"), "", self.t("vol.start_text"), ""]
            L += [work_line(m, k, lang=lang) for k in start]
            L.append("")
        if written and written["chapters"]:
            L += ["## " + self.t("vol.chapters"), ""]
            online = v.get("status") in ("released", "writing")
            for ch in written["chapters"]:
                L += ["### " + self.t("vol.chapter", n=ch["number"], title=detex(chapter_title(m, code, ch, lang))), ""]
                if online:
                    url, ok = online_url(m, code, lang, ch)
                    L += [self.t("vol.chapter_online" if ok else "vol.chapter_online_en", link=url), ""]
                terms = [concept_term(m, c, lang) for c in ch["concepts"]]
                if terms:
                    shown = ", ".join(detex(t) for t in terms[:8])
                    if len(terms) > 8:
                        shown = self.t("vol.more_ideas", shown=shown, n=len(terms) - 8)
                    L += [self.t("vol.key_ideas", shown=shown), ""]
                keys = [k for k in dict.fromkeys(ch["sources"]) if k in m.works]
                L += [work_line(m, k, lang=lang) for k in sort_works(m, keys)]
                L.append("")
        elif plan.get("Chapters") and not plan["Chapters"].startswith("See "):
            L += ["## " + self.t("vol.plan_chapters"), "", plan["Chapters"], ""]
        extra = [k for k in works if code in m.extra_volumes.get(k, ()) and all(v != code for v, _ in m.cited.get(k, []))]
        if extra:
            L += ["## " + self.t("vol.more_works"), "", self.t("vol.more_works_text"), ""]
            L += [work_line(m, k, lang=lang) for k in sort_works(m, extra)]
            L.append("")
        if plan.get("Sources") and not (written and written["chapters"]):
            L += ["## " + self.t("vol.plan_sources"), "", plan["Sources"], ""]
        courses = m.course_by_volume.get(code, [])
        if courses:
            L += ["## " + self.t("vol.courses"), ""]
            L += [course_line(c, lang=lang) for c in sorted(courses, key=lambda c: (c.get("institution", ""), c["title"]))]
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
            L += ["## " + self.t("vol.people"), "", self.t("vol.people_text"), ""]
            L += [person_line(m, p, lang=lang) for p in people]
            L.append("")
        recent = [k for k in works if int(m.works[k].get("year") or 0) >= 2020 and m.works[k].get("type") != "book"]
        if recent:
            L += ["## " + self.t("vol.recent"), "", self.t("vol.recent_text"), ""]
            recent.sort(key=lambda k: (-int(m.works[k].get("year") or 0), k))
            L += [work_line(m, k, lang=lang) for k in recent]
            L.append("")
        if plan.get("Recent research"):
            L += ["## " + self.t("vol.plan_recent"), "", plan["Recent research"], ""]
        if plan.get("Mathlib"):
            L += ["## " + self.t("vol.formal"), "", self.t("vol.formal_text"), "", plan["Mathlib"], ""]
        L += self.footer()
        self.put(path, L)

    # topic pages
    def topic(self, name: str, intro: str, body: list[str]):
        path = f"topics/{name}.md"
        title = self.t(f"{name}.title")
        L = [f"# {title}", "", self.edition_line(path), "", f"[Awesome Math 3.0](../README.md) / {title}", "", intro, ""] + body
        L += self.footer()
        self.put(path, L)

    def by_shelf(self, keys, count_key: str = "", show_volumes=True, order=None) -> list[str]:
        """Works grouped by their first shelf (the shelf of the first volume that cites them)."""
        m, hb = self.m, self.hb
        groups = collections.defaultdict(list)
        for k in keys:
            vols = m.work_volumes.get(k)
            if vols:
                groups[m.shelf_of(vols[0])].append(k)
        L = []
        for letter in hb.shelves:
            ks = groups.get(letter)
            if not ks:
                continue
            L += [f"## {self.shelf_name(letter)}", ""]
            if count_key:
                L += [self.t(count_key, n=self.num(len(ks))), ""]
            ks = order(ks) if order else sort_works(m, ks)
            L += [work_line(m, k, show_volumes=show_volumes, lang=self.lang) for k in ks]
            L.append("")
        return L

    def paths(self):
        m, hb, lang = self.m, self.hb, self.lang
        body = []
        for p in hb.paths:
            goals = ", ".join(vol_title_link(m, c, lang=lang) for c in p["goals"] if c in hb.volumes)
            body += [f"## {path_heading(p)}", "", self.t("paths.head", reader=p["reader"], goals=goals, volumes=self.t("n_volumes", n=len(p["codes"])), pages=self.num(p["pages"])), ""]
            if p["note"]:
                body += [p["note"], ""]
            for i, c in enumerate(p["codes"], 1):
                if c in hb.volumes:
                    body.append(self.t("paths.item", i=i, link=vol_title_link(m, c, lang=lang), status=status_text(hb.volumes[c], lang)))
            body.append("")
        self.topic("paths", self.t("paths.intro"), body)

    def books(self):
        m = self.m
        keys = [k for k in m.works if m.works[k].get("type") == "book" and m.work_volumes.get(k)]

        def order(ks):
            return sorted(ks, key=lambda k: (-len(m.cited.get(k, [])), 0 if m.works[k].get("open") else 1, k))

        self.topic("books", self.t("books.intro", n=self.num(len(keys))), self.by_shelf(keys, "books.count", order=order))

    def free(self):
        m = self.m
        keys = [k for k in m.works if m.works[k].get("open") and m.work_volumes.get(k)]
        self.topic("free", self.t("free.intro", n=self.num(len(keys))), self.by_shelf(keys, "free.count"))

    def recent(self):
        m = self.m
        keys = [k for k in m.works if int(m.works[k].get("year") or 0) >= 2020 and m.works[k].get("type") != "book" and m.work_volumes.get(k)]

        def order(ks):
            return sorted(ks, key=lambda k: (-int(m.works[k].get("year") or 0), k))

        self.topic("recent", self.t("recent.intro", n=self.num(len(keys))), self.by_shelf(keys, "recent.count", order=order))

    def history(self):
        m = self.m
        keys = [k for k in m.works if "mathshistory.st-andrews.ac.uk" in (m.works[k].get("url") or "") and m.work_volumes.get(k)]
        self.topic("history", self.t("history.intro"), self.by_shelf(keys))

    def people(self):
        m, hb, lang = self.m, self.hb, self.lang
        ids = m.people_on_page()
        groups = collections.defaultdict(list)
        for pid in ids:
            sh = m.person_shelves(pid)
            if sh:
                groups[sh[0]].append(pid)
        body = []
        for letter in hb.shelves:
            ps = groups.get(letter)
            if not ps:
                continue
            ps.sort(key=lambda p: (-len(m.person_volumes.get(p, [])), -len(m.person_works.get(p, [])), m.person_name[p].split()[-1], m.person_name[p]))
            body += [f"## {self.shelf_name(letter)}", ""]
            body += [person_line(m, p, lang=lang) for p in ps]
            body.append("")
        orgs = [pid for pid in m.person_records if m.person_records[pid].get("kind") == "organization"]
        if orgs:
            body += ["## " + self.t("people.organizations"), ""] + [person_line(m, p, lang=lang) for p in sorted(orgs)] + [""]
        self.topic("people", self.t("people.intro"), body)

    def courses(self):
        m, hb, lang = self.m, self.hb, self.lang
        body = []
        for letter in hb.shelves:
            cs = [c for c in m.courses if c.get("volumes") and m.shelf_of(c["volumes"][0]) == letter]
            if not cs:
                continue
            body += [f"## {self.shelf_name(letter)}", ""]
            for lv in hb.levels:
                group = [c for c in cs if c.get("level") == lv]
                if group:
                    body += [f"### {self.level_name(lv)} ({letter})", ""]
                    body += [course_line(c, "../volumes/", m, lang) for c in sorted(group, key=lambda c: (c.get("institution", ""), c["title"]))]
                    body.append("")
        if not body:
            body = [self.t("courses.none", guide="../" + self.up + "CONTRIBUTING.md"), ""]
        self.topic("courses", self.t("courses.intro"), body)

    def resources(self):
        m, lang = self.m, self.lang
        body = []
        for gid in RESOURCE_GROUPS:
            items = [r for r in m.resources if r.get("group") == gid]
            if items:
                body += [f"## {STRINGS[lang]['resource_group'][gid]}", ""] + [resource_line(r, lang) for r in sorted(items, key=lambda r: r["title"].lower())] + [""]
        if not body:
            body = [self.t("resources.none"), ""]
        self.topic("resources", self.t("resources.intro"), body)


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

    def cited_volumes(self, key: str) -> set[str]:
        """The volumes whose written chapters cite the key."""
        return {code for code, wv in self.hb.written.items() for ch in wv["chapters"] if key in ch["sources"]}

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

    def strings(self):
        """The table of fixed strings: the same keys in each language, and no em dash or en dash."""
        w = "tools/awesome.py:STRINGS"
        base = STRINGS["en"]
        for lang in LANGS:
            table = STRINGS.get(lang)
            if table is None:
                self.fault(w, f"no strings for {lang!r}")
                continue
            for k in sorted(set(base) ^ set(table)):
                self.fault(w, f"key {k!r} is not in both en and {lang}")
            for k in sorted(set(base) & set(table)):
                a, b = base[k], table[k]
                if isinstance(a, dict) and isinstance(b, dict) and lang != "en" and k != "shelf":
                    for kk in sorted(set(a) ^ set(b)):
                        self.fault(w, f"{k}.{kk} is not in both en and {lang}")
            for k, text in flat_strings(table):
                if any(d in text for d in DASHES):
                    self.fault(w, f"{lang}.{k} has an em dash or an en dash")

    def run(self):
        hb = self.hb
        ids = {}
        urls = {}
        self.aliases()
        self.strings()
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
            if wk.get("key") in hb.refs and set(wk.get("volumes") or []) <= self.cited_volumes(wk["key"]):
                self.fault(w, "the handbook cites this key in all its volumes; remove the record")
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
        groups = set(RESOURCE_GROUPS)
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


def flat_strings(table, prefix: str = ""):
    """Every text in a string table, as (key, text)."""
    items = table.items() if isinstance(table, dict) else enumerate(table)
    for k, v in items:
        key = f"{prefix}{k}"
        if isinstance(v, str):
            yield key, v
        elif isinstance(v, (dict, list, tuple)):
            yield from flat_strings(v, key + ".")


def check_pages(files: dict[str, str]) -> list[str]:
    """The pages of every edition: the internal links, and no em dash in the text that the generator writes."""
    faults = check_internal_links(files)
    for path, text in sorted(files.items()):
        if "\u2014" in text:
            faults.append(f"{path}: has an em dash")
    return faults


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
    files = {}
    for lang in LANGS:
        files.update(Pages(m, lang).build())
    return hb, data, m, files


def cmd_build(args) -> int:
    hb, data, m, files = generate(handbook_dir(args.handbook))
    problems = check_pages(files)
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
        # set the sparse patterns again: a clone made by an older version can miss some of them
        subprocess.run(["git", "-C", dest, "sparse-checkout", "set", "--no-cone", *SPARSE], check=True)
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
    for lang in LANGS[1:]:
        code = next((c for c in hb.order if c in hb.translated.get(lang, {}) and hb.written.get(c, {}).get("chapters")), None)
        if code:
            ch = hb.written[code]["chapters"][0]
            probes.append(f"{site_root(lang)}/read/{code.lower()}/")
            if ch["folder"] in hb.translated[lang][code]["chapters"]:
                probes.append(f"{site_root(lang)}/read/{code.lower()}/{ch['slug']}/")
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
