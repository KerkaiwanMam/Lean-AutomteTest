"""Build a one-page website from the Very Hard Way lessons (docs/very-hard-way/*.md).

Usage (from the repo root):
    python "4. script folder/build_vhw_site.py"            # writes docs/very-hard-way/site/index.html
    python "4. script folder/build_vhw_site.py" --out x.html

The converter handles only the Markdown the lessons use: headings, fenced code,
lists, tables, block quotes, <details>/<summary>, **bold**, *italic*, `code`,
[links](x.md) and <http://autolinks>. Standard library only.
"""
import argparse
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "very-hard-way"
OUT = SRC / "site" / "index.html"
LESSON_RE = re.compile(r"^(\d\d)-[\w-]+\.md$")


def lesson_id(name):
    """'03-runner.md' -> 'lesson-03'; 'README.md' -> 'start'; anything else -> None."""
    if name == "README.md":
        return "start"
    m = LESSON_RE.match(name)
    return f"lesson-{m.group(1)}" if m else None


# ---------- inline ----------

def inline(text):
    codes = []

    def keep(m):
        codes.append(f"<code>{html.escape(m.group(1), quote=False)}</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep, text)
    autolinks = []

    def keep_url(m):
        url = m.group(1)
        autolinks.append(f'<a href="{html.escape(url)}" rel="noopener">{html.escape(url)}</a>')
        return f"\x01{len(autolinks) - 1}\x01"

    text = re.sub(r"<(https?://[^>\s]+)>", keep_url, text)
    text = html.escape(text, quote=False)

    def link(m):
        label, target = m.group(1), m.group(2)
        if target.startswith("http"):
            return f'<a href="{html.escape(target)}" rel="noopener">{label}</a>'
        lid = lesson_id(pathlib.PurePosixPath(target).name) if "/" not in target else None
        if lid:
            return f'<a href="#{lid}">{label}</a>'
        # A file outside this course: show where it lives instead of a dead link.
        return f'<span class="xref" title="{html.escape(target)}">{label}</span>'

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"\x01(\d+)\x01", lambda m: autolinks[int(m.group(1))], text)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)


def split_row(line):
    """Split a table row on | that are not inside backticks."""
    cells, cur, in_code = [], "", False
    for ch in line.strip().strip("|"):
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code and not cur.endswith("\\"):
            cells.append(cur.strip())
            cur = ""
        else:
            cur += ch
    cells.append(cur.strip())
    # GitHub tables need "\\|" for a pipe inside a cell, even inside backticks; show it as a plain pipe.
    return [c.replace("\\|", "|") for c in cells]


# ---------- blocks ----------

CALLOUTS = (("⚠️", "warn", "ระวัง"), ("💡", "tip", "เกร็ด"), ("🏛️", "tip", "เบื้องหลัง"))


def quote(lines, ctx):
    body = [l[1:].lstrip() if l.startswith(">") else l for l in lines]
    first = next((l for l in body if l.strip()), "")
    checks = [re.search(r"`([^`]+)`", l) for l in body if l.startswith("✅")]
    if checks and all(l.startswith("✅") or not l.strip() for l in body):
        items = "".join(f"<li><code>{html.escape(m.group(1), quote=False)}</code></li>" for m in checks if m)
        cmd = f"python tools/vhw_check.py {ctx['num']}" if ctx.get("num") else "python tools/vhw_check.py all"
        return (f'<aside class="check"><p class="lab">Check ที่ต้องผ่าน (รันเองด้วยคำสั่งด้านล่าง)</p><ul>{items}</ul>'
                f'<p class="cmd">ตรวจด้วย <code>{cmd}</code></p></aside>')
    for mark, cls, label in CALLOUTS:
        if first.startswith(mark):
            body[body.index(first)] = first[len(mark):].lstrip()
            return f'<aside class="{cls}"><p class="lab">{label}</p>{blocks(body, ctx)}</aside>'
    return f"<blockquote>{blocks(body, ctx)}</blockquote>"


def blocks(lines, ctx):
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
        elif s.startswith("```"):
            lang = s[3:].strip()
            j = i + 1
            while j < n and not lines[j].strip().startswith("```"):
                j += 1
            code = html.escape("\n".join(lines[i + 1:j]), quote=False)
            tag = f'<span class="lang">{lang}</span>' if lang else ""
            out.append(f'<div class="code">{tag}<button type="button" class="copy">Copy</button>'
                       f"<pre><code>{code}</code></pre></div>")
            i = j + 1
        elif s == "<details>":
            depth, j = 1, i + 1
            while j < n and depth:
                t = lines[j].strip()
                depth += (t == "<details>") - (t == "</details>")
                j += 1
            inner = lines[i + 1:j - 1]
            summ = ""
            if inner and inner[0].strip().startswith("<summary>"):
                summ = re.sub(r"</?summary>", "", inner[0].strip())
                inner = inner[1:]
            kind = "answer" if summ == "เฉลย" else "hint"
            out.append(f'<details class="{kind}"><summary>{inline(summ)}</summary>'
                       f"<div>{blocks(inner, ctx)}</div></details>")
            i = j
        elif m := re.match(r"(#{1,4}) (.*)", s):
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
        elif re.fullmatch(r"-{3,}", s):
            out.append("<hr>")
            i += 1
        elif s.startswith(">"):
            j = i
            while j < n and lines[j].strip().startswith(">"):
                j += 1
            out.append(quote([l.strip() for l in lines[i:j]], ctx))
            i = j
        elif s.startswith("|"):
            j = i
            while j < n and lines[j].strip().startswith("|"):
                j += 1
            rows = [split_row(l) for l in lines[i:j]]
            head = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append(f'<div class="scroll"><table class="stack"><thead><tr>{head}</tr></thead>'
                       f"<tbody>{body}</tbody></table></div>")
            i = j
        elif re.match(r"([-*]|\d+\.) ", s):
            ordered = s[0].isdigit()
            items = []
            while i < n and re.match(r"([-*]|\d+\.) ", lines[i].strip()):
                items.append(re.sub(r"^([-*]|\d+\.) ", "", lines[i].strip()))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(t)}</li>" for t in items) + f"</{tag}>")
        else:
            para = []
            while i < n and lines[i].strip() and not re.match(r"(```|#|>|\||<details>|([-*]|\d+\.) |-{3,}$)",
                                                              lines[i].strip()):
                para.append(lines[i].strip())
                i += 1
            if not para:  # a line no rule took: show it as text rather than loop forever
                para, i = [s], i + 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


# ---------- lessons ----------

def parse_lesson(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    title = lines[0].lstrip("# ").strip()
    num = LESSON_RE.match(path.name).group(1) if LESSON_RE.match(path.name) else ""
    name = title.split("·", 1)[1].strip() if "·" in title else title
    lead, meta, module, minutes = "", "", "", ""
    rest = lines[1:]
    for k, l in enumerate(rest[:6]):
        if l.startswith("> ") and not lead:
            lead = l[2:].strip()
            rest[k] = ""
        elif l.startswith("**โมดูล:**"):
            module = re.search(r"\*\*โมดูล:\*\* ([^·]+· [^·]+?) ·", l).group(1).strip()
            minutes = (re.search(r"\*\*เวลา:\*\* ([^·]+)", l) or [None, ""])[1].strip()
            # keep only what the page does not show elsewhere (prev/next links become buttons)
            parts = [p.strip() for p in l.split(" · **") if not re.match(r"\**(โมดูล|บทก่อนหน้า|บทถัดไป)", p.strip())]
            meta = " · ".join(p if p.startswith("**") else "**" + p for p in parts)
            rest[k] = ""
    # Drop the footer nav (last '---' and the ← / → line): the page draws its own.
    while rest and not rest[-1].strip():
        rest.pop()
    if rest and ("←" in rest[-1] or "→" in rest[-1]) and ".md)" in rest[-1]:
        rest.pop()
        while rest and (not rest[-1].strip() or rest[-1].strip() == "---"):
            rest.pop()
    ctx = {"num": num if num not in ("00", "01") else ""}
    return {"id": lesson_id(path.name), "num": num, "name": name, "lead": lead, "meta": meta,
            "module": module, "minutes": minutes, "body": blocks(rest, ctx)}


def parse_readme(path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    lead = next(l[2:].strip() for l in lines if l.startswith("> "))
    meta = next(l for l in lines if l.startswith("**ประเภท:**"))
    # Sections after the first '---', minus the table of contents (the page shows it as the layer picture).
    body = text.split("\n---\n", 1)[1]
    body = re.sub(r"\n## สารบัญ\n.*?(?=\n## )", "\n", body, flags=re.S)
    return {"lead": lead, "meta": meta, "body": blocks(body.splitlines(), {})}


# ---------- page ----------

def build():
    lessons = [parse_lesson(p) for p in sorted(SRC.glob("*.md")) if LESSON_RE.match(p.name)]
    readme = parse_readme(SRC / "README.md")
    modules = []
    for l in lessons:
        if not modules or modules[-1][0] != l["module"]:
            modules.append((l["module"], []))
        modules[-1][1].append(l)

    nav = "".join(
        f'<p class="mod">{html.escape(m)}</p>'
        + "".join(f'<a href="#{l["id"]}" data-id="{l["id"]}"><b>{l["num"]}</b><span>{html.escape(l["name"])}</span></a>'
                  for l in ls)
        for m, ls in modules)

    by_num = {l["num"]: l for l in lessons}
    layers = [("4 · The Framework", "auto-wait, Page Object, รายงานสำหรับ CI", ["08", "09", "10", "11"]),
              ("3 · The Drivers", "คุยกับ API, database และ browser เอง", ["05", "06", "07"]),
              ("2 · The Engine", "assertion, runner, fixture", ["02", "03", "04"])]
    stack = "".join(
        f'<div class="layer"><div class="lname"><strong>{html.escape(t)}</strong><span>{d}</span></div><div class="bricks">'
        + "".join(f'<a href="#{by_num[x]["id"]}"><b>{x}</b>{html.escape(by_num[x]["name"])}</a>' for x in nums)
        + "</div></div>"
        for t, d, nums in layers)

    arts = []
    for k, l in enumerate(lessons):
        prev_l = lessons[k - 1] if k else None
        next_l = lessons[k + 1] if k + 1 < len(lessons) else None
        pager = ""
        if prev_l:
            pager += f'<a class="prev" href="#{prev_l["id"]}"><small>บทก่อนหน้า</small>{prev_l["num"]} · {html.escape(prev_l["name"])}</a>'
        if next_l:
            pager += f'<a class="next" href="#{next_l["id"]}"><small>บทถัดไป</small>{next_l["num"]} · {html.escape(next_l["name"])}</a>'
        arts.append(
            f'<article id="{l["id"]}" class="lesson" hidden>'
            f'<header class="lhead"><div class="num">{l["num"]}</div><div>'
            f'<p class="kicker">{html.escape(l["module"])}</p><h1>{html.escape(l["name"])}</h1>'
            f'<p class="lead">{inline(l["lead"])}</p><p class="meta">{inline(l["meta"])}</p></div></header>'
            f'<div class="body">{l["body"]}</div>'
            f'<div class="done"><label><input type="checkbox" id="done-{l["num"]}" data-num="{l["num"]}"> ทำบทนี้เสร็จแล้ว</label></div>'
            f'<nav class="pager">{pager}</nav></article>')

    page = TEMPLATE.replace("{{NAV}}", nav).replace("{{STACK}}", stack) \
        .replace("{{LEAD}}", inline(readme["lead"])).replace("{{META}}", inline(readme["meta"])) \
        .replace("{{README}}", readme["body"]).replace("{{LESSONS}}", "\n".join(arts)) \
        .replace("{{COUNT}}", str(len(lessons)))
    return page, lessons


TEMPLATE = (pathlib.Path(__file__).resolve().parent / "templates" / "vhw_site.html").read_text(encoding="utf-8") \
    if (pathlib.Path(__file__).resolve().parent / "templates" / "vhw_site.html").exists() else ""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()
    if not TEMPLATE:
        print("missing template: 4. script folder/templates/vhw_site.html", file=sys.stderr)
        return 1
    page, lessons = build()
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    checks = page.count('class="check"')
    print(f"{len(lessons)} lessons, {checks} check boxes, {len(page.encode('utf-8')) // 1024} KB -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
