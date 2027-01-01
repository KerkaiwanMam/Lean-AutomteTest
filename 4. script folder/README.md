# 4. Script Folder — content tools

Python 3 standard library only. Run from the repository root.

| Script | Workflow step | What it does |
|---|---|---|
| `run_all.py` | 2, 3 | Runs all checks below and prints a summary — run before and after every edit |
| `content_inventory.py` | 1 | Lists every content file (roadmap input, docs, practice-app requirements, test suites) with size and structure signals; `--md` for a report table |
| `roadmap_coverage.py` | 1 | Searches the terms of each roadmap topic in the modules (or `--corpus FILE`) and writes `1. memory folder/roadmap-coverage.csv` — a keyword signal only, never an audit status |
| `audit_structure.py` | 3 | Every module has header, objectives, labs, quiz, answers, checklist; quiz questions = answers · `--curriculum` checks the master curriculum (8 sections per chapter, in order, status on every content-map row) · `--vhw` checks `docs/very-hard-way/` lessons (title, meta, overview, steps, summary, quiz = answers, references, footer) and that each lesson's `✅ Check` names are exactly the checks `tools/vhw_check.py` runs for it, in the same order · `--plan` checks the weekly plan in `01-course-overview.md` §7 against the §3 hours table: every core module and SA used exactly once (split modules give each part's hours in brackets), week hours = sum of parts, heading totals match, each week within ±3 h of the stated weekly load, named Labs exist · `--rsb` checks `docs/robot-step-by-step/` lessons: standard sections, a `tests/robot-step-by-step/stepNN/` snapshot per lesson, and every code block introduced with ไฟล์ `tests/robot-step-by-step/...` equals that file |
| `build_vhw_site.py` | 3 | Builds one web page from `docs/very-hard-way/*.md` (template `templates/vhw_site.html`) → `docs/very-hard-way/site/index.html`: lesson menu, hash routing per lesson, ✅ Check boxes, Copy on code blocks, "done" ticks kept in the browser. Handles only the Markdown the lessons use — re-run after every lesson edit |
| `build_course_site.py` + `site_pages.py` + `mdsite.py` | 2, 3 | Builds the learner website of the whole course → `docs/site/index.html` (template `templates/course_site.html`, one file, works offline): knowledge map with learner-group and skill-track buttons, 7 track pages, all 23 lessons, exercises, the two lesson series, SA1–SA4, cheat sheets, templates, contents page with heading search, "practice and exams" page (weights §5, quiz per module, Final Exam from M22 §3), flashcards from the quizzes, "my skills", source library and source status. Tracks and assessments come from `docs/curriculum/course.toml`, module cards from `docs/curriculum/<track>.toml` (fields and rules: `docs/curriculum/README.md`), lesson text from `docs/**/*.md`, sources from `references.md`. `site_pages.py` decides which file is which page and leaves out `docs/instructor/`, `docs/audit/` and drafts; `mdsite.py` is the Markdown converter (nested lists, task boxes, GitHub-style heading ids). Page ids and checkbox ids must stay the same, because learners' progress is stored under them. Exits 1 on wrong curriculum data (prerequisites that differ from the lesson header or form a loop, a lab without a deliverable, fewer than 2 sources without a stated gap, a REF that is missing, superseded or was never opened), dead links to pages or sections, text of a Markdown file that is missing from its page, unconverted Markdown or bad tag nesting. `--check` validates the curriculum data without writing. Needs Python 3.11+ (`tomllib`) |
| `sanitize_handbooks.py` | 1, 3 | Makes the course copies of the two Robot handbooks (INP-002 handbook, INP-003 field manual, kept outside the repo) → `docs/site/handbook/`: replaces the source project's identifiers (system, bank, screen, menu, field and column names, menu codes, variables, Jenkins names) with made-up ones (CoreApp, Payee, 9000xx …), adds a notice bar with a link back to the site, then scans the copy for leftovers and exits 1 if any. The real names are kept in `4. script folder/local/handbook-identifiers.json`, which Git ignores (CL-044): never commit it; its format is in the script's docstring. `--check-only` scans the existing copies; without the local file it runs only the general rules and says so. The site builder links to these copies (home page, M11/M12 practice box, Workbook) and fails if one is missing |
| `md_toc.py` | 2, 3 | Writes or checks (`--check`) the table of contents between `<!-- TOC -->` markers |
| `check_links.py` | 3 | Broken relative links; `--urls` lists external URLs (candidates for the reference folder) |
| `text_lint.py` | 2 | Duplicate English/Thai words, non-canonical term spelling (uses `3. asset folder/glossary.md`), trailing spaces |
| `extract_claims.py` | 1 | Builds/updates `1. memory folder/fact-check-queue.csv` — keeps status/ref_ids between runs |
| `apply_verdicts.py` | 1, 4 | Applies `1. memory folder/fact-check-verdicts.csv` (rules matched by file + text snippet, so they survive edits) and lists remaining `todo` · a claim with `REF-xxx` on its own line is verified automatically when every cited source is verified in `references.md` |
| `exam_bank.py` | 2, 3 | Final exam bank (`docs/instructor/final-exam/`): `check` (format, answers, REF ids, blueprint quotas, excluded AC topics, bare option letters) · `stats` · `build --seed N` draws a 60-question form with shuffled options into the git-ignored `exam-forms/` |
| `compare_versions.py` | 3 | Original vs edited: word counts, headings added/removed, section order, links/REF IDs, similarity, `--diff` |
| `prompt-templates/` | 1, 3 | Reusable prompts: fact-check a claim, review narrative flow |

```bash
python "4. script folder/run_all.py"
python "4. script folder/run_all.py" docs/modules/M02-test-design-techniques.md
python "4. script folder/compare_versions.py" original.md docs/modules/M02-test-design-techniques.md --diff
python "4. script folder/content_inventory.py" --md
python "4. script folder/roadmap_coverage.py" --corpus docs/02-master-curriculum.md
python "4. script folder/md_toc.py" docs/02-master-curriculum.md        # after editing headings
python "4. script folder/extract_claims.py" && python "4. script folder/apply_verdicts.py"
python "4. script folder/exam_bank.py" check && python "4. script folder/exam_bank.py" build --seed 2027
```

Fact-check queue statuses: `todo` → `verified` / `corrected` / `outdated` / `unverifiable` / `skip` (not a factual claim).
