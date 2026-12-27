"""Check that every course module follows the standard module format.

Usage:  python "4. script folder/audit_structure.py" [docs/modules/M01-....md ...]
        python "4. script folder/audit_structure.py" --curriculum [docs/02-master-curriculum.md]
        python "4. script folder/audit_structure.py" --vhw   (docs/very-hard-way/ lessons vs tools/vhw_check.py)
        python "4. script folder/audit_structure.py" --plan  (01-course-overview.md: §7 weekly plan vs §3 hours)
        python "4. script folder/audit_structure.py" --rsb   (docs/robot-step-by-step/ lessons vs tests/robot-step-by-step/stepNN/)
The --curriculum mode checks that every chapter of the master curriculum has the 8 standard sections
in order, at least 3 objectives, and a status mark on every content-map row.
Exit code 1 when a required section is missing or quiz questions/answers do not match.
"""
from __future__ import annotations

import re
import sys

from _common import ROOT, rel

REQUIRED = {
    "header": r"^> \*\*Level \d",
    "objectives": r"^## 🎯 Learning Objectives|^## 🎯 Objectives",
    "lab": r"^## 🧪 Lab",
    "quiz": r"^## ✅ Check Your Understanding",
    "answers": r"<details>",
    "checklist": r"^## 📋 ",
}


def audit(path):
    text = path.read_text(encoding="utf-8")
    problems = []
    # A module may opt out of sections on purpose:  <!-- audit-exempt: lab, quiz, answers (reason) -->
    exempt_m = re.search(r"<!--\s*audit-exempt:\s*([^>(]*)", text)
    exempt = {e.strip() for e in exempt_m.group(1).split(",")} if exempt_m else set()
    for name, pattern in REQUIRED.items():
        if name not in exempt and not re.search(pattern, text, re.M):
            problems.append(f"missing {name}")

    labs = len(re.findall(r"^## 🧪 Lab", text, re.M))
    objectives = 0
    m = re.search(r"^## 🎯[^\n]*\n(.*?)(?=^---|^## )", text, re.M | re.S)
    if m:
        objectives = len(re.findall(r"^\d+\. ", m.group(1), re.M))

    questions = answers = 0
    q = re.search(r"^## ✅ Check Your Understanding\n(.*?)<details>(.*?)</details>", text, re.M | re.S)
    if q:
        questions = len(re.findall(r"^\d+\. ", q.group(1), re.M))
        answers = len(re.findall(r"^\d+\. ", q.group(2), re.M))
        if questions != answers:
            problems.append(f"quiz {questions} questions vs {answers} answers")

    return {"file": rel(path), "objectives": objectives, "labs": labs, "questions": questions,
            "answers": answers, "words": len(text.split()), "problems": problems}


CHAPTER_SECTIONS = ["Learning Objectives", "Content Map", "Concepts & Technical Deep Dive", "Design:",
                    "Practical Example", "Workshop", "Engineering Assignment & Deliverables", "Recommended Reading"]
STATUS_MARKS = ["✅", "✏️", "🆕", "📝", "⛔"]


def audit_curriculum(path):
    """Check a master-curriculum file: every '## Chapter N' has the 8 standard sections, in order."""
    text = path.read_text(encoding="utf-8")
    chapters = re.split(r"^## Chapter ", text, flags=re.M)[1:]
    bad = 0
    totals = dict.fromkeys(STATUS_MARKS, 0)
    print(f"{'chapter':<62} {'obj':>3} {'rows':>4} {'labs':>4}  " + " ".join(STATUS_MARKS) + "  problems")
    for i, block in enumerate(chapters, start=1):
        block = re.split(r"^# ", block, flags=re.M)[0]          # stop at the next part/appendix heading
        title = block.splitlines()[0].strip()
        heads = re.findall(r"^### (.+)$", block, re.M)
        problems, pos = [], -1
        if not title.startswith(f"{i} "):
            problems.append(f"expected chapter {i}")
        for want in CHAPTER_SECTIONS:
            idx = next((k for k, h in enumerate(heads) if want in h), None)
            if idx is None:
                problems.append(f"missing '{want}'")
            elif idx < pos:
                problems.append(f"'{want}' out of order")
            else:
                pos = idx
        if any(not h.startswith(f"{i}.") for h in heads):
            problems.append("section number does not match chapter")

        def section(name):
            m = re.search(rf"^### [^\n]*{re.escape(name)}[^\n]*\n(.*?)(?=^### |\Z)", block, re.M | re.S)
            return m.group(1) if m else ""
        objectives = len(re.findall(r"^\d+\. ", section("Learning Objectives"), re.M))
        cmap = [l for l in section("Content Map").splitlines() if re.match(rf"^\| {i}\.[A-Z] ", l)]
        labs = len(re.findall(rf"^\| (?:{i}\.\d+|\d) \|", section("Workshop"), re.M))
        marks = {s: sum(1 for l in cmap if s in l.rsplit("|", 2)[-2]) for s in STATUS_MARKS}
        for s in STATUS_MARKS:
            totals[s] += marks[s]
        if objectives < 3:
            problems.append(f"only {objectives} objectives")
        if not cmap:
            problems.append("empty content map")
        if any(sum(1 for s in STATUS_MARKS if s in l.rsplit('|', 2)[-2]) == 0 for l in cmap):
            problems.append("content-map row without status")
        bad += bool(problems)
        print(f"{title[:62]:<62} {objectives:>3} {len(cmap):>4} {labs:>4}  "
              + " ".join(f"{marks[s]:>2}" for s in STATUS_MARKS) + f"  {'; '.join(problems) or 'OK'}")
    print(f"\n{len(chapters)} chapters · content-map rows by status: "
          + " · ".join(f"{s} {totals[s]}" for s in STATUS_MARKS) + f" · {bad} chapter(s) with problems")
    return 1 if bad else 0


VHW_DIR = "docs/very-hard-way"
VHW_ALWAYS = {"title": r"^# \d\d · ", "subtitle": r"^> ", "meta": r"^\*\*โมดูล:\*\*.*\*\*เวลา:\*\*",
              "overview": r"^## ภาพรวม", "summary": r"^## สรุป", "footer": r"^\[← "}
VHW_LESSON = {"objectives": r"^\*\*วัตถุประสงค์:\*\*", "quiz": r"^## ทบทวน", "references": r"^## อ้างอิง",
              "steps": r"^## ขั้นที่ 1 "}
# Lessons 02-10 end with the same idea in the real tools, so learners can map what they built (CL-035).
VHW_BRIDGE = {"bridge": r"^## เรื่องเดียวกันใน Playwright และ Robot$"}
VHW_BRIDGE_LESSONS = {f"{n:02d}" for n in range(2, 11)}


def audit_vhw():
    """Check docs/very-hard-way/: lesson format, quiz vs answers, and that the ✅ Check names in each lesson
    are exactly the checks tools/vhw_check.py runs for that lesson (so lesson text and checker stay in sync)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("vhw_check", ROOT / "tools" / "vhw_check.py")
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    files = sorted((ROOT / VHW_DIR).glob("[0-9][0-9]-*.md"))
    bad = 0
    print(f"{'lesson':<46} {'steps':>5} {'quiz':>4} {'ans':>4} {'checks':>6}  problems")
    for path in files:
        text = path.read_text(encoding="utf-8")
        lid = path.name[:2]
        lesson = lid in checker.LESSONS
        rules = {**VHW_ALWAYS, **(VHW_LESSON if lesson else {}), **(VHW_BRIDGE if lid in VHW_BRIDGE_LESSONS else {})}
        problems = [f"missing {n}" for n, p in rules.items() if not re.search(p, text, re.M)]
        if lid in VHW_BRIDGE_LESSONS and re.search(VHW_BRIDGE["bridge"], text, re.M):
            order = [m.start() for m in (re.search(VHW_BRIDGE["bridge"], text, re.M), re.search(r"^## สรุป", text, re.M)) if m]
            if len(order) == 2 and order[0] > order[1]:
                problems.append("Playwright/Robot section must come before สรุป")
        steps = len(re.findall(r"^## ขั้นที่ \d+ ", text, re.M))
        questions = answers = 0
        q = re.search(r"^## ทบทวน\n(.*?)<details>(.*?)</details>", text, re.M | re.S)
        if q:
            questions = len(re.findall(r"^\d+\. ", q.group(1), re.M))
            answers = len(re.findall(r"^\d+\. ", q.group(2), re.M))
            if questions != answers or questions == 0:
                problems.append(f"quiz {questions} questions vs {answers} answers")
        in_text = re.findall(r"✅ \*\*Check:\*\* `([^`]+)`", text)
        if lesson:
            expected = [name for name, _ in checker.LESSONS[lid][1]]
            missing = [n for n in expected if n not in in_text]
            unknown = [n for n in in_text if n not in expected]
            if missing:
                problems.append(f"checks not in lesson: {missing}")
            if unknown:
                problems.append(f"lesson names unknown checks: {unknown}")
            if [n for n in in_text if n in expected] != expected:
                problems.append("checks appear in a different order than the checker runs them")
        elif in_text:
            problems.append(f"lesson {lid} has no checks in vhw_check.py but names {in_text}")
        bad += bool(problems)
        print(f"{rel(path):<46} {steps:>5} {questions:>4} {answers:>4} {len(in_text):>6}  {'; '.join(problems) or 'OK'}")
    total = sum(len(c) for _, c in checker.LESSONS.values())
    print(f"\n{len(files)} lessons · {total} checks in tools/vhw_check.py · {bad} lesson(s) with problems")
    return 1 if bad or not files else 0


def _table(section):
    rows = []
    for line in section.splitlines():
        if line.startswith("|") and not re.match(r"^\|[\s|:-]+\|$", line):
            rows.append([c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]])
    return rows[1:]


def audit_plan(path=None):
    """The weekly plan (§7) must use every core module and Skills Assessment of the §3 table exactly once
    (a module split over weeks gives the hours of each part in brackets), each week's hours must be the sum
    of its parts, and the totals in the §3 and §7 headings must match the table."""
    path = path or ROOT / "docs" / "01-course-overview.md"
    text = path.read_text(encoding="utf-8")
    sec = lambda n: re.search(rf"^## {n}\.([^\n]*)\n(.*?)(?=^## )", text, re.M | re.S)
    problems = []

    hours, supp = {}, set()
    head3, body3 = sec(3).groups()
    for cells in _table(body3):
        lvl, mod, name, hrs = cells[:4]
        sa = re.search(r"Skills Assessment (\d)", name)
        key = f"SA{sa.group(1)}" if not mod and sa else re.sub(r"[\[\]*]|\(.*", "", mod).strip()
        if not key or not hrs.isdigit():
            continue
        if name.startswith("ภาคเสริม"):
            supp.add(key)
        else:
            hours[key] = int(hrs)
    core = sum(v for k, v in hours.items() if not k.startswith("SA"))
    total = sum(hours.values())
    for figure, label in ((core, "core modules"), (total, "with Skills Assessments")):
        if f"{figure} ชั่วโมง" not in head3:
            problems.append(f"§3 heading does not state {figure} ชั่วโมง ({label})")

    head7, body7 = sec(7).groups()
    used = {}
    weeks = _table(body7)
    if weeks and len(weeks[0]) != 4:
        print(f"{rel(path)} §7: expected columns สัปดาห์ | โมดูล | ชม. | ผลงานที่ต้องส่ง, found {len(weeks[0])}")
        print("  PROBLEM §7 table has no ชม. column\n1 problem(s)")
        return 1
    for week, mods, hrs, _ in weeks:
        week_sum = 0
        for part in [x.strip() for x in mods.split(",")]:
            m = re.match(r"(M\d\d|SA\d)\b(?:.*?(\d+) ชม\.)?", part)
            if not m:
                problems.append(f"week {week}: cannot read {part!r}")
                continue
            key = m.group(1)
            if key in supp:
                problems.append(f"week {week}: {key} is a supplement (ภาคเสริม), keep it out of the plan")
                continue
            if key not in hours:
                problems.append(f"week {week}: {key} is not in the §3 table")
                continue
            h = int(m.group(2)) if m.group(2) else hours[key]
            used[key] = used.get(key, 0) + h
            week_sum += h
        if not hrs.isdigit() or int(hrs) != week_sum:
            problems.append(f"week {week}: ชม. column says {hrs}, its parts add up to {week_sum}")
    for key, h in hours.items():
        if used.get(key, 0) != h:
            problems.append(f"{key}: §3 gives {h} h, the plan gives {used.get(key, 0)} h")
    planned = sum(used.values())
    m = re.search(r"(\d+) สัปดาห์.*?~(\d+) ชม\./สัปดาห์.*?รวม (\d+) ชม\.", head7)
    if not m:
        problems.append("§7 heading should read 'N สัปดาห์ (... ~H ชม./สัปดาห์ · รวม T ชม.)'")
    else:
        n, per, tot = map(int, m.groups())
        if n != len(weeks):
            problems.append(f"§7 heading says {n} weeks, the table has {len(weeks)}")
        if tot != planned or tot != total:
            problems.append(f"§7 heading says {tot} h, plan adds up to {planned}, §3 table to {total}")
        for week, _, hrs, _ in weeks:
            if hrs.isdigit() and abs(int(hrs) - per) > 3:
                problems.append(f"week {week}: {hrs} h is far from ~{per} h a week")

    lab_ids = {m for f in (ROOT / "docs" / "modules").glob("M*.md")
               for m in re.findall(r"^## 🧪 Lab (\d\d\.\d)", f.read_text(encoding="utf-8"), re.M)}
    for ref in re.findall(r"Lab (\d\d\.\d)(?:–(\d\d\.\d))?", body7):
        for lab in filter(None, ref):
            if lab not in lab_ids:
                problems.append(f"§7 names Lab {lab}, which no module has")

    print(f"{rel(path)} §7: {len(weeks)} weeks · {planned} h planned · §3 table {core} h core + "
          f"{total - core} h Skills Assessment = {total} h")
    for p in problems:
        print("  PROBLEM", p)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


RSB_SECTIONS = {
    "goals": r"^## เป้าหมาย$",
    "why": r"^## ทำไม",
    "steps": r"^## ขั้นที่ 1 ",
    "mistakes": r"^## ผิดบ่อย$",
    "self-check": r"^## ✅ ตรวจตัวเอง$",
    "exercise": r"^## แบบฝึก",
    "answer": r"<details><summary>แนวคำตอบ</summary>",
    "summary": r"^## สรุป$",
    "handbook box": r"^## 📖 อ่านต่อในคู่มือช่าง$",
}
RSB_SUMMARY_LESSON = {"goals", "exercise", "answer", "handbook box"}  # lesson 09 is a recap page without steps
RSB_FILE_RE = re.compile(r"^ไฟล์ `(tests/robot-step-by-step/[^`]+)`\s*$")


def audit_rsb():
    """Robot Framework ทีละขั้น: every lesson has the standard sections (incl. the handbook reading box, whose
    #anchors must exist in docs/site/handbook/), every lesson 01-08 has its runnable
    snapshot folder, and every code block introduced with  ไฟล์ `tests/robot-step-by-step/...`  is exactly
    the content of that file (so what learners copy is what was run)."""
    docs = ROOT / "docs" / "robot-step-by-step"
    lessons = sorted(docs.glob("[0-9][0-9]-*.md"))
    print(f"{'lesson':<52} {'blocks':>6} {'files':>5}  problems")
    bad = 0
    for path in lessons:
        num = path.name[:2]
        text = path.read_text(encoding="utf-8")
        problems = []
        needed = RSB_SECTIONS if num != "09" else {k: v for k, v in RSB_SECTIONS.items() if k in RSB_SUMMARY_LESSON}
        for name, pattern in needed.items():
            if not re.search(pattern, text, re.M):
                problems.append(f"missing {name}")
        if num != "09" and not (ROOT / "tests" / "robot-step-by-step" / f"step{num}").is_dir():
            problems.append(f"no snapshot folder tests/robot-step-by-step/step{num}")
        lines = text.splitlines()
        blocks = files = 0
        for i, line in enumerate(lines):
            m = RSB_FILE_RE.match(line)
            if not m:
                continue
            blocks += 1
            target = ROOT / m.group(1)
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j >= len(lines) or not lines[j].startswith("```"):
                problems.append(f"line {i + 1}: no code block after the file name")
                continue
            k = j + 1
            while k < len(lines) and not lines[k].startswith("```"):
                k += 1
            shown = "\n".join(lines[j + 1:k]).strip()
            if not target.is_file():
                problems.append(f"line {i + 1}: {m.group(1)} does not exist")
                continue
            files += 1
            if target.read_text(encoding="utf-8").strip() != shown:
                problems.append(f"line {i + 1}: code differs from {m.group(1)}")
        for target, anchor in re.findall(r"\]\((\.\./site/handbook/[^)#]+)#([^)]+)\)", text):
            page = (path.parent / target).resolve()
            if not page.is_file():
                problems.append(f"handbook copy missing: {target}")
            elif f'id="{anchor}"' not in page.read_text(encoding="utf-8"):
                problems.append(f"no #{anchor} in {page.name}")
        bad += bool(problems)
        print(f"{rel(path):<52} {blocks:>6} {files:>5}  {'; '.join(problems) or 'OK'}")
    snaps = sorted((ROOT / "tests" / "robot-step-by-step").glob("step[0-9][0-9]"))
    print(f"\n{len(lessons)} lessons · {len(snaps)} snapshot folders · {bad} lesson(s) with problems")
    return 1 if bad or not lessons else 0


def main(argv):
    if argv and argv[0] == "--rsb":
        return audit_rsb()
    if argv and argv[0] == "--plan":
        return audit_plan()
    if argv and argv[0] == "--vhw":
        return audit_vhw()
    if argv and argv[0] == "--curriculum":
        return audit_curriculum(ROOT / (argv[1] if len(argv) > 1 else "docs/02-master-curriculum.md"))
    paths = [ROOT / a for a in argv] if argv else sorted((ROOT / "docs" / "modules").glob("M*.md"))
    rows = [audit(p) for p in paths]
    print(f"{'module':<52} {'obj':>3} {'labs':>4} {'quiz':>4} {'ans':>4} {'words':>6}  problems")
    for r in rows:
        print(f"{r['file']:<52} {r['objectives']:>3} {r['labs']:>4} {r['questions']:>4} {r['answers']:>4} {r['words']:>6}  "
              f"{'; '.join(r['problems']) or 'OK'}")
    bad = [r for r in rows if r["problems"]]
    print(f"\n{len(rows)} modules · {sum(r['labs'] for r in rows)} labs · {sum(r['questions'] for r in rows)} quiz questions · "
          f"{len(bad)} with problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
