# Contributing

Thank you for your help. This guide tells you how to add an entry, how to correct an entry, and how the pages are made.

## How the list is made

The pages in `README.md`, `shelves/`, `volumes/`, `topics/` and `vi/` are generated. Do not edit them by hand. The generator `tools/awesome.py` reads two sources:

- The data of [math3-handbook](https://github.com/tamnd/math3-handbook) at the commit in `data/handbook.lock`: the shelves, the levels, the volumes and their prerequisites, the chapters, the concepts, the reading paths and the references. To change one of these, open a pull request in math3-handbook.
- The curated data in `data/`: courses, people, extra works and general resources. To change one of these, open a pull request here.

## The Vietnamese edition

The folder `vi/` has the Vietnamese edition.
It has the same pages and the same file names as the English edition.
The generator makes both editions from the same data.
Do not edit the pages in `vi/` by hand.

- The fixed text of the pages is in the table `STRINGS` in `tools/awesome.py`, with one dictionary for each language.
  To change a sentence, change it in the table.
  To add a sentence, add the same key to each language.
- The volume titles and the chapter titles come from `i18n/vi/` in math3-handbook.
  When a volume or a chapter has no Vietnamese file, the page shows the English title.
- The terms after "Khái niệm chính" come from the `vi` field of `concepts/*.yaml` in math3-handbook.
  When a concept has no `vi` field, the page shows the English term.
- A volume page links the files `<dir>-vi.pdf` and `<dir>-vi.epub` only when `data/handbook.lock` lists them.
  It links the Vietnamese site, `https://math3.tamnd.com/vi/read/<code>/`, only when the handbook has the volume in Vietnamese.
  For a chapter with no Vietnamese file, it links the English chapter.
- The notes of works, courses and people stay in English.
  Write them in English only.
- Use the Vietnamese terms of the handbook, as in `docs/vi-terms-audit.md` and `docs/languages.md` of math3-handbook.
  For example, a volume is "tập", a shelf is "kệ sách", and topology is "tôpô".

## Set up

You need [uv](https://docs.astral.sh/uv/). Then:

```sh
uv run tools/awesome.py sync      # fetch the handbook data and build the pages
uv run tools/awesome.py check     # check the curated data
uv run tools/awesome.py build     # build the pages again after a change
uv run --group dev pytest         # run the tests
```

The `sync` command fetches only the data files of the handbook, about 50 MB.

## Add an entry

1. Open the page of the course, the person or the work. The page must show what the entry says: the title, the institution and the term of a course, the name of a person, the title and the authors of a work.
2. Add a record to the file of its shelf: `data/courses/<shelf>.yaml`, `data/people/<shelf>.yaml` or `data/works/<shelf>.yaml`. General resources go in `data/resources.yaml`. The fields of each kind of record are in the section below.
3. Write the note: one sentence in plain English, at most 40 words, that tells the reader what they get. Do not use em dashes or en dashes. Do not use words of praise, such as "beautiful" or "powerful". Say what the entry does.
4. Set `checked` to the date on which you opened the page.
5. Run `check` and `build`, and commit the data and the pages together.

Do not add a link that you did not open. Do not make a link from a pattern, such as a course number put into the address of another course.

## The fields of a record

A course:

```yaml
- id: mit-18-06-2010
  title: Linear Algebra
  number: "18.06"
  institution: MIT OpenCourseWare
  instructors: [Gilbert Strang]
  term: Spring 2010
  url: https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/
  materials: [video, notes, problems, exams]
  free: true
  level: undergraduate
  volumes: [A1]
  note: The video lectures of Strang, with problem sets and exams with solutions.
  checked: 2026-12-27
```

The materials are `video`, `notes`, `problems`, `solutions`, `exams`, `book` and `code`. The levels are `elementary`, `middle`, `high`, `undergraduate`, `graduate` and `research`.

A person:

```yaml
- id: noether-emmy
  name: Emmy Noether
  aliases: [E. Noether]
  born: 1882
  died: 1935
  shelves: [A]
  volumes: [A4, A7]
  field: Abstract algebra
  note: Made ideals and chain conditions the language of algebra.
  links:
    mactutor: https://mathshistory.st-andrews.ac.uk/Biographies/Noether_Emmy/
  checked: 2026-12-27
```

The link kinds are `homepage`, `mactutor`, `institution`, `wikipedia`, `blog`, `genealogy` and `orcid`. For a living person, give only professional facts and links. Do not add an email address, a social media account or a photo. The `aliases` join the forms of the name that the handbook uses, so that the people page counts the person one time. An organization has `kind: organization` and no `shelves`.

An extra work has the fields of a reference of the handbook (`key`, `type`, `authors`, `title`, `year`, and `doi`, `url`, `arxiv` or `isbn`), with `volumes`, `note` and `checked`. Its key must not exist in the handbook. If the handbook already cites the work, the list prints the record of the handbook.

A general resource has `id`, `group`, `title`, `url`, `free`, `note` and `checked`, and `shelves` if it is for some shelves only. The groups are `search`, `reference`, `questions`, `history`, `formal`, `software`, `texts` and `courses`.

## Names of people

The handbook cites some authors with more than one spelling of the name, for example "P. Erdős" and "Paul Erdős". The file `data/aliases.yaml` joins these names, so that the people page shows one person.

```yaml
people:
  - name: Paul Erdős
    aliases: [P. Erdős]
organizations:
  - OpenAI
not_organizations: []
```

- The first name is the name on the pages.
- Add a name only when the works show that the names are one person. Two people can have the same family name and the same initials, for example Klaus Wagner and Klaus W. Wagner.
- A person with a record in `data/people/` keeps the other names in the `aliases` field of the record.
- `organizations` lists authors that are organizations, when the words of the name do not show it. `not_organizations` lists single names of people, which the generator would take as organizations.

## Correct an entry

If a link is dead or an entry is wrong, open an issue with the template "Dead link or wrong entry", or send a pull request that corrects the record. If the entry comes from the handbook, the correction goes to math3-handbook.

## Pull requests

- Keep one subject in one pull request.
- Give the pull request the labels that fit: `kind/data` for data, `kind/feature` or `kind/fix` for the generator, `kind/ci` for the workflows, and a `shelf/<letter>` label for data of one shelf.
- The CI workflow must pass.

## Automatic checks

Two workflows run on a schedule. The link check runs each Monday. It opens the issue "Dead links" with the label `links/dead` when a link in the data files does not open, and it closes the issue when all links open again. To fix a dead link, find the new address of the page or use the copy in the Internet Archive, and change the record and its `checked` date. The sync runs each day. When the handbook has a new release, it opens a pull request from the branch `sync/handbook` with the label `kind/sync`. Read the diff of the generated pages, and then merge the pull request.

## Releases

The maintainer makes the releases. A patch version, for example v0.1.1, releases the work that is done during a milestone. A minor version, for example v0.2.0, closes a milestone.

1. Open a pull request with the label `kind/release`. In it, set the version in `pyproject.toml`, and move the items under "Unreleased" in `CHANGELOG.md` to a new section for the version.
2. Merge the pull request.
3. Push the tag, for example `git tag v0.1.1 && git push origin v0.1.1`.

The release workflow runs the CI checks again. Then it makes sure that the tag and the version in `pyproject.toml` are the same, and it creates the GitHub release with the notes from `CHANGELOG.md`.

## Style

Write in plain technical English, in the style of ASD-STE100: short sentences, one subject in each sentence, the active voice, and common words. Do not break a line in the middle of a sentence. Do not use em dashes or en dashes.
