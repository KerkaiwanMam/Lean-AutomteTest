"""Markdown -> HTML for the course website (standard library only).

Covers the Markdown the course uses: headings (with GitHub-style ids), fenced code (also inside
list items), nested and ordered lists, task-list checkboxes, lazy continuation lines, tables,
block quotes with callouts, <details>/<summary>, **bold**, *italic*, `code`, links and <autolinks>.

Links are handed to a resolver so the caller decides what a link to another file becomes.
"""
import html
import re
import unicodedata

ITEM = re.compile(r"([-*]|\d+\.) ")
BLOCK_START = re.compile(r"(```|#{1,6} |>|\||<details>|-{3,}$)")
CALLOUTS = (("⚠️", "warn", "ระวัง"), ("💡", "tip", "เกร็ด"), ("🏛️", "tip", "เบื้องหลัง"))


def slug(text):
    """GitHub-like heading id: lower case, drop punctuation and symbols (emoji too), spaces -> '-'."""
    plain = re.sub(r"`([^`]*)`", r"\1", text)
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", plain)
    plain = re.sub(r"[*_]", "", plain).strip().lower()
    out = "".join(ch for ch in plain if ch in "-_ " or unicodedata.category(ch)[0] not in "PS")
    return out.replace(" ", "-")  # no trim: GitHub keeps the "-" left by a leading emoji ("🚀 Notes" -> "-notes")


def indent(line):
    return len(line) - len(line.lstrip(" "))


class Renderer:
    """resolve(target) -> (kind, value): kind 'page' -> value '#id' or '#id|section',
    'file' -> repo path shown as text, 'url' -> external URL, 'local' -> path relative to the
    site page (a file published beside it), 'missing' -> label only."""

    def __init__(self, resolve, page_id="", checks_cmd=None):
        self.resolve = resolve
        self.page_id = page_id
        self.checks_cmd = checks_cmd
        self.boxes = 0
        self.headings = []  # (level, id, text)

    # ---------- inline ----------
    def inline(self, text):
        keep = []

        def stash(s):
            keep.append(s)
            return f"\x00{len(keep) - 1}\x00"

        text = re.sub(r"`([^`]+)`", lambda m: stash(f"<code>{html.escape(m.group(1), quote=False)}</code>"), text)
        text = re.sub(r"<(https?://[^>\s]+)>",
                      lambda m: stash(f'<a href="{html.escape(m.group(1))}" rel="noopener">{html.escape(m.group(1))}</a>'),
                      text)
        text = re.sub(r"<details><summary>(.*?)</summary>(.*?)</details>",
                      lambda m: stash(f'<details class="hint"><summary>{self.inline(m.group(1))}</summary>'
                                      f'<div><p>{self.inline(m.group(2))}</p></div></details>'), text)
        text = re.sub(r"<br\s*/?>", lambda m: stash("<br>"), text)
        # a few inline tags and character entities written in the source are kept as HTML
        text = re.sub(r"</?(?:b|i|em|strong|code|kbd|sub|sup)>", lambda m: stash(m.group(0)), text)
        text = re.sub(r"&(?:[a-z]+|#\d+);", lambda m: stash(m.group(0)), text)
        text = html.escape(text, quote=False)
        text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: self.link(m.group(1), m.group(2)), text)
        text = re.sub(r"\*\*(.+?)\*\*(?!\*)", r"<strong>\1</strong>", text)  # "**a *b***" closes on the last two
        text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
        for _ in range(2):  # stashed items can hold other stashed items (code inside a link label)
            text = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], text)
        return text

    def link(self, label, target):
        kind, value = self.resolve(html.unescape(target))
        if kind == "url":
            return f'<a href="{html.escape(value)}" rel="noopener">{label}</a>'
        if kind == "page":
            page, _, sec = value.partition("|")
            data = f' data-sec="{html.escape(sec)}"' if sec else ""
            return f'<a href="#{page}"{data}>{label}</a>'
        if kind == "local":  # a page shipped beside the site (e.g. handbook/*.html), opened in the same frame
            return f'<a href="{html.escape(value)}">{label}</a>'
        if kind == "file":
            return f'<span class="xref" title="ไฟล์ในโปรเจกต์: {html.escape(value)}">{label}</span>'
        return label

    # ---------- blocks ----------
    def blocks(self, lines):
        out, i, n = [], 0, len(lines)
        while i < n:
            line = lines[i]
            s = line.strip()
            if not s:
                i += 1
            elif s.startswith("```"):
                i = self.fence(lines, i, out)
            elif s.startswith("<details") and "</details>" in s:
                out.append(f"<div>{self.inline(s)}</div>")
                i += 1
            elif s == "<details>" or s.startswith("<details"):
                depth, j = 1, i + 1
                while j < n and depth:
                    t = lines[j].strip()
                    depth += t.startswith("<details") - (t == "</details>")
                    j += 1
                inner = lines[i + 1:j - 1]
                summ = ""
                same = re.search(r"<summary>(.*?)</summary>", s)
                if same:
                    summ = same.group(1)
                elif inner and inner[0].strip().startswith("<summary>"):
                    summ = re.sub(r"</?summary>", "", inner[0].strip())
                    inner = inner[1:]
                kind = "answer" if "เฉลย" in summ or "answer" in summ.lower() else "hint"
                out.append(f'<details class="{kind}"><summary>{self.inline(summ)}</summary>'
                           f"<div>{self.blocks(inner)}</div></details>")
                i = j
            elif m := re.match(r"(#{1,6}) (.*)", s):
                level, text = len(m.group(1)), m.group(2).strip()
                hid = slug(text)
                self.headings.append((level, hid, text))
                out.append(f'<h{level} id="{self.page_id}__{html.escape(hid)}">{self.inline(text)}</h{level}>')
                i += 1
            elif re.fullmatch(r"-{3,}|\*{3,}", s):
                out.append("<hr>")
                i += 1
            elif s.startswith(">"):
                j = i
                while j < n and lines[j].strip().startswith(">"):
                    j += 1
                out.append(self.quote([l.strip() for l in lines[i:j]]))
                i = j
            elif s.startswith("|"):
                j = i
                while j < n and lines[j].strip().startswith("|"):
                    j += 1
                out.append(self.table(lines[i:j]))
                i = j
            elif ITEM.match(s):
                i = self.list_(lines, i, out)
            else:
                para = []
                while i < n and lines[i].strip() and not BLOCK_START.match(lines[i].strip()) \
                        and not ITEM.match(lines[i].strip()):
                    para.append(lines[i].strip())
                    i += 1
                if not para:
                    para, i = [s], i + 1
                out.append(f"<p>{self.inline(' '.join(para))}</p>")
        return "\n".join(out)

    def fence(self, lines, i, out):
        n = len(lines)
        pad = indent(lines[i])
        lang = lines[i].strip()[3:].strip()
        j = i + 1
        while j < n and not lines[j].strip().startswith("```"):
            j += 1
        body = [l[pad:] if l[:pad].strip() == "" else l.lstrip() for l in lines[i + 1:j]]
        code = html.escape("\n".join(body), quote=False)
        tag = f'<span class="lang">{html.escape(lang)}</span>' if lang else ""
        out.append(f'<div class="code">{tag}<button type="button" class="copy">Copy</button>'
                   f"<pre><code>{code}</code></pre></div>")
        return j + 1

    def quote(self, lines):
        body = [l[1:].lstrip() if l.startswith(">") else l for l in lines]
        first = next((l for l in body if l.strip()), "")
        checks = [re.search(r"`([^`]+)`", l) for l in body if l.startswith("✅ **Check:**")]
        if checks and all(l.startswith("✅ **Check:**") or not l.strip() for l in body):
            items = "".join(f"<li><code>{html.escape(m.group(1), quote=False)}</code></li>" for m in checks if m)
            cmd = f'<p class="cmd">ตรวจด้วย <code>{html.escape(self.checks_cmd)}</code></p>' if self.checks_cmd else ""
            return f'<aside class="check"><p class="lab">Check ที่ต้องผ่าน (รันเองด้วยคำสั่งด้านล่าง)</p><ul>{items}</ul>{cmd}</aside>'
        for mark, cls, label in CALLOUTS:
            if first.startswith(mark):
                body[body.index(first)] = first[len(mark):].lstrip()
                return f'<aside class="{cls}"><p class="lab">{label}</p>{self.blocks(body)}</aside>'
        return f"<blockquote>{self.blocks(body)}</blockquote>"

    def table(self, rows_src):
        rows = [split_row(l) for l in rows_src]
        if len(rows) < 2 or not re.fullmatch(r"[\s|:-]+", rows_src[1].strip()):
            return "".join(f"<p>{self.inline(l.strip())}</p>" for l in rows_src)
        head = "".join(f"<th>{self.inline(c)}</th>" for c in rows[0])
        body = "".join("<tr>" + "".join(f"<td>{self.inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
        return (f'<div class="scroll"><table class="stack"><thead><tr>{head}</tr></thead>'
                f"<tbody>{body}</tbody></table></div>")

    def list_(self, lines, i, out):
        n = len(lines)
        base = indent(lines[i])
        first = ITEM.match(lines[i].strip())
        ordered = first.group(1)[0].isdigit()
        start = int(first.group(1)[:-1]) if ordered else 1
        items, in_fence = [], False
        while i < n:
            l = lines[i]
            s = l.strip()
            if in_fence:
                items[-1].append(l[base:] if l[:base].strip() == "" else s)
                in_fence = not s.startswith("```")
                i += 1
                continue
            if not s:
                j = i + 1
                while j < n and not lines[j].strip():
                    j += 1
                if j < n and (indent(lines[j]) > base or
                              (indent(lines[j]) == base and ITEM.match(lines[j].strip()) and
                               ITEM.match(lines[j].strip()).group(1)[0].isdigit() == ordered)):
                    items[-1].append("")
                    i += 1
                    continue
                break
            ind = indent(l)
            m = ITEM.match(s)
            if m and ind == base:
                if m.group(1)[0].isdigit() != ordered:
                    break
                items.append([s[m.end():]])
            elif ind > base:
                items[-1].append(l[base:])
                if s.startswith("```"):
                    in_fence = True
            elif not BLOCK_START.match(s) and not m and lines[i - 1].strip():
                items[-1].append("  " + s)  # lazy continuation of the item's paragraph
            else:
                break
            i += 1
        tag = "ol" if ordered else "ul"
        attr = f' start="{start}"' if ordered and start != 1 else ""
        out.append(f"<{tag}{attr}>" + "".join(self.item(it) for it in items) + f"</{tag}>")
        return i

    def item(self, it):
        first = it[0]
        box = ""
        cm = re.match(r"\[([ xX])\] ", first)
        if cm:
            self.boxes += 1
            checked = " checked" if cm.group(1) in "xX" else ""
            box = (f'<input type="checkbox" class="tick" id="cb-{self.page_id}-{self.boxes}"{checked} '
                   f'aria-label="ทำได้แล้ว">')
            first = first[cm.end():]
        # dedent continuation lines by their smallest indent
        rest = it[1:]
        pad = min((indent(l) for l in rest if l.strip()), default=0)
        rest = [l[pad:] for l in rest]
        # the first paragraph = first line + following lines until a blank line or a block start
        para, k = [first], 0
        while k < len(rest) and rest[k].strip() and not BLOCK_START.match(rest[k].strip()) \
                and not ITEM.match(rest[k].strip()):
            para.append(rest[k].strip())
            k += 1
        head = self.inline(" ".join(para))
        tail = self.blocks(rest[k:]) if any(l.strip() for l in rest[k:]) else ""
        cls = ' class="task"' if box else ""
        if box:
            head = f"<label>{box}<span>{head}</span></label>"
        return f"<li{cls}>{head}{tail}</li>"


def split_row(line):
    """Split a table row on | that are not inside backticks and not escaped."""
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
    return [c.replace("\\|", "|") for c in cells]
