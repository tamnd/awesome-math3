# Changelog

All important changes to this list and its tools are in this file. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html). A minor version closes a milestone. A patch version releases the work that is done during a milestone.

## [Unreleased]

## [0.5.1] - 2026-12-27

This release adds the course for F8, syncs the list with math3-handbook v0.1.62 and fixes one heading of the volume pages (#28, #29).

### Added

- A course for F8 Model Theory: C1.1 Model Theory of the University of Oxford, with lecture notes and problem sheets. Now each volume that is released or being written has at least one course.

### Changed

- A curated work whose key the handbook now cites keeps its curated volumes. The list prints the handbook record of the work, and it shows the work under "More works" on each curated volume that does not cite it. The check fails only when the handbook cites the key in all the curated volumes, because then the record has no use. Three such records (marker2002, hodges1993 and takeuti1987) are removed.

### Fixed

- The section "Recent research in the plan" of the volume pages has a level 2 heading. Before, it had a level 3 heading and showed as a part of the section above it, for example "Courses" or "People".

## [0.5.0] - 2026-12-27

This release closes milestone M5, the Vietnamese edition. The list now has a Vietnamese README and Vietnamese pages for the 10 shelves, the 302 volumes and the topics (#25).

### Added

- A Vietnamese edition in `vi/`. The generator writes it from the same data as the English pages, with the same file names. The volume and chapter titles come from the Vietnamese files of the handbook, and the concept terms come from the `vi` field of the concept registry. Each volume page links the Vietnamese PDF and EPUB when the release in `data/handbook.lock` has them, and the Vietnamese site when the handbook has the volume in Vietnamese. The notes of works, courses and people stay in English. Each English page links its Vietnamese page, and each Vietnamese page links back.

## [0.4.0] - 2026-12-27

This release closes milestone M4, the link check and the sync. The two workflows came out in v0.2.1, and both ran on main with success. The weekly link check found no dead links, and the daily sync opened and merged its first pull request (#15).

## [0.3.0] - 2026-12-27

This release closes milestone M3, the curation by shelf. The list now has 193 courses, 286 people and 764 works that are not in the handbook references. Each released volume has at least one course, and each planned volume has some works.

### Added

- Curated data for shelves D and C: 30 courses (14 for D, 16 for C), 62 people (31 for each shelf) and 221 more works for the planned volumes of D and C. Eighteen works and two courses that other shelves already have now list the D and C volumes too.

### Changed

- The notes of the works use plain descriptions in place of praise words such as "the standard text" and "the reference".

## [0.2.2] - 2026-12-27

This patch release adds the curated data of eight shelves in milestone M3.

### Added

- Curated data for shelves S and F: 64 courses (47 for S, 17 for F), 64 people (32 for each shelf) and 52 more works for the planned volumes of F.
- Curated data for shelves A and T: 18 courses (11 for A, 7 for T), 65 people (34 for A, 31 for T) and 172 more works for the planned volumes of A and T.
- Curated data for shelves N and P: 53 courses (34 for N, 19 for P), 65 people (33 for N, 32 for P) and 167 more works for the planned volumes of N and P.
- Curated data for shelves G and X: 28 courses (19 for G, 9 for X), 30 people for G and 152 more works for the planned volumes of G and X. Eleven works that other shelves already have now list the G and X volumes too.

## [0.2.1] - 2026-12-27

This patch release adds the two scheduled workflows of milestone M4.

### Added

- The weekly link check workflow. Each Monday it opens all links in the data files. It opens an issue with the label `links/dead` when links are dead, updates that issue on the next runs, and closes it when all links open again.
- The `--report` option of the `links` command. It writes the list of dead and blocked links as Markdown for the issue.
- The daily sync workflow. Each day it syncs the list with the newest math3-handbook release. When the pages change, it opens or updates a pull request from the branch `sync/handbook` with the label `kind/sync`.

### Changed

- The pages follow math3-handbook release v0.1.60. The list now has 1184 chapters and 5,921 works, 1,983 of them free. F8 Model Theory is now being written.

## [0.2.0] - 2026-12-27

This release closes milestone M2, the resources and the people.

### Added

- 60 general resources in `data/resources.yaml`, in eight groups: search, reference works, questions, history, formal mathematics, software, open textbooks and open courses.
- A Resources section on each shelf page, with the resources for that shelf.
- `data/aliases.yaml` joins the different spellings of the name of one person. It has 237 people. It also lists the authors that are organizations.

### Changed

- The people page shows each person one time. The volumes and the cited works of all spellings of a name are added together. The page now has 736 people, not 689, because more authors now have the three cited works that put them on the page.

## [0.1.0] - 2026-12-27

This release closes milestone M1, the generator and the first pages.

### Added

- The generator `tools/awesome.py` reads the data of the handbook at a locked commit and writes the README, 10 shelf pages, 302 volume pages and 8 topic pages.
- The commands `build`, `check`, `links`, `sync` and `stats`.
- The checks of the data: the schemas, the notes, the URLs, the dates and the links between the pages.
- A CI workflow that checks the data, builds the pages, runs the tests and ruff, and runs awesome-lint on the README.
- A release workflow that creates a GitHub release from a version tag, with the notes from this file.
- Dependabot for the actions and the uv lock, two issue forms and a pull request template.
- The guide for contributors in `CONTRIBUTING.md`.

### Fixed

- The build gives the same pages on Linux and on macOS.

[Unreleased]: https://github.com/tamnd/awesome-math3/compare/v0.5.1...HEAD
[0.5.1]: https://github.com/tamnd/awesome-math3/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/tamnd/awesome-math3/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/tamnd/awesome-math3/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/tamnd/awesome-math3/compare/v0.2.2...v0.3.0
[0.2.2]: https://github.com/tamnd/awesome-math3/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/tamnd/awesome-math3/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/tamnd/awesome-math3/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/tamnd/awesome-math3/releases/tag/v0.1.0
