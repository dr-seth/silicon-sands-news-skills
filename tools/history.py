#!/usr/bin/env python3
"""Silicon Sands News article history.

Keeps one Markdown file per published issue in ./issues and a row per issue
in ./index.csv. Standard library only. It never contacts Substack.

  python3 -I history.py add <final draft.md> --date YYYY-MM-DD [--title T] [--subtitle S] [--audience only_paid|everyone]
  python3 -I history.py list [n]                     # latest n issues (default 8)
  python3 -I history.py search <words>               # search titles, subtitles and text
  python3 -I history.py reindex                      # rebuild index.csv from the files in ./issues
  python3 -I history.py import-export <export_dir>   # load a Substack export Seth downloaded

`add` takes the title from the first "# " heading of the draft when --title
is not given. Adding an issue that is already in the history replaces it.

No subscriber data is ever copied here: only posts.csv and the post HTML are
read from an export.
"""
import csv
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ISSUES = os.path.join(HERE, "issues")
INDEX = os.path.join(HERE, "index.csv")
BASE = "https://siliconsandstudio.substack.com"  # only used to record each issue's public URL
FIELDS = ["date", "type", "audience", "title", "subtitle", "words", "text", "source", "slug", "url", "file"]


# ---------- HTML to Markdown ----------
class MD(HTMLParser):
    SKIP = {"script", "style", "svg", "button", "form", "noscript"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip, self.href, self.lists = [], 0, [], []

    def w(self, s):
        self.out.append(s)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self.skip += 1
            return
        if self.skip:
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.w("\n\n" + "#" * int(tag[1]) + " ")
        elif tag in ("p", "div", "figure", "figcaption", "tr", "table"):
            self.w("\n\n")
        elif tag == "br":
            self.w("\n")
        elif tag in ("strong", "b"):
            self.w("**")
        elif tag in ("em", "i"):
            self.w("*")
        elif tag == "blockquote":
            self.w("\n\n> ")
        elif tag in ("ul", "ol"):
            self.lists.append([tag, 0])
            self.w("\n")
        elif tag == "li":
            if self.lists:
                self.lists[-1][1] += 1
                kind, n = self.lists[-1]
                self.w("\n" + "  " * (len(self.lists) - 1) + ("- " if kind == "ul" else "%d. " % n))
            else:
                self.w("\n- ")
        elif tag in ("td", "th"):
            self.w(" | ")
        elif tag == "a":
            self.href.append(a.get("href") or "")
            self.w("[")
        elif tag == "img":
            alt = (a.get("alt") or a.get("title") or "image").strip()
            self.w("\n\n![%s](%s)\n\n" % (alt, a.get("src") or ""))
        elif tag == "iframe" and a.get("src"):
            self.w("\n\n%s\n\n" % a["src"])
        elif tag == "hr":
            self.w("\n\n---\n\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag in ("strong", "b"):
            self.w("**")
        elif tag in ("em", "i"):
            self.w("*")
        elif tag == "a":
            h = self.href.pop() if self.href else ""
            self.w("](%s)" % h if h else "]")
        elif tag in ("ul", "ol"):
            if self.lists:
                self.lists.pop()
            self.w("\n")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6", "p", "blockquote"):
            self.w("\n\n")

    def handle_data(self, d):
        if not self.skip:
            self.w(re.sub(r"\s+", " ", d))


def to_md(h):
    p = MD()
    p.feed(h or "")
    t = "".join(p.out)
    t = re.sub(r"\[\s*\]\([^)]*\)", "", t)          # empty links
    t = re.sub(r"\*\*\s*\*\*|\*\s*\*", "", t)        # empty emphasis
    t = re.sub(r"[ \t]+\n", "\n", t)
    t = re.sub(r"\[\s*(!\[[^\]]*\]\([^)]*\))\s*\]\([^)]*\)", r"\1", t)  # image wrapped in a link
    t = re.sub(r"\n([ \t]*(?:-|\d+\.))[ \t]*\n+(?=\S)", r"\n\1 ", t)          # list marker split from its text
    t = re.sub(r"\n>[ \t]*(?=\n)", "\n", t)                                    # empty quote lines
    t = re.sub(r"\n[ \t]+(?=\S)(?![-\d])", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip() + "\n"


# ---------- index ----------
def load():
    if not os.path.exists(INDEX):
        return []
    with open(INDEX, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(rows):
    rows.sort(key=lambda r: r["date"])
    with open(INDEX, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def kind(title, typ):
    if typ == "podcast" or title.upper().startswith("LISTEN NOW"):
        return "podcast"
    return "tech-extra" if "TECH-EXTRA" in title.upper() or "TECH EXTRA" in title.upper() else "weekly"


def fm(v):
    return '"' + (v or "").replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def put(rows, date, typ, audience, title, subtitle, slug, body, text, source):
    os.makedirs(ISSUES, exist_ok=True)
    name = "%s-%s.md" % (date[:10], re.sub(r"[^a-z0-9-]+", "-", slug.lower()).strip("-")[:70])
    row = {
        "date": date[:10], "type": kind(title, typ), "audience": audience, "title": title.strip(),
        "subtitle": (subtitle or "").strip(), "words": str(len(body.split())), "text": text,
        "source": source, "slug": slug, "url": "%s/p/%s" % (BASE, slug), "file": "issues/" + name,
    }
    head = "---\n" + "".join("%s: %s\n" % (k, fm(row[k])) for k in FIELDS if k != "file") + "---\n\n"
    with open(os.path.join(ISSUES, name), "w", encoding="utf-8") as f:
        f.write(head + "# " + row["title"] + "\n\n" + (("*" + row["subtitle"] + "*\n\n") if row["subtitle"] else "") + body)
    for old in [r for r in rows if r["slug"] == slug]:
        rows.remove(old)
        if old["file"] != row["file"] and os.path.exists(os.path.join(HERE, old["file"])):
            os.remove(os.path.join(HERE, old["file"]))
    rows.append(row)
    return row


# ---------- sources ----------
def import_export(d):
    rows = load()
    posts = list(csv.DictReader(open(os.path.join(d, "posts.csv"), encoding="utf-8")))
    n = miss = 0
    for p in posts:
        if p["is_published"] != "true" or not p["post_date"]:
            continue
        slug = p["post_id"].split(".", 1)[1]
        path = os.path.join(d, "posts", p["post_id"] + ".html")
        if not os.path.exists(path):
            miss += 1
            continue
        body = to_md(open(path, encoding="utf-8").read())
        put(rows, p["post_date"], p["type"], p["audience"], p["title"], p["subtitle"], slug, body, "full", "substack-export")
        n += 1
    save(rows)
    print("imported %d issues; %d listed without an HTML file" % (n, miss))


def opt(a, name, default=""):
    return a[a.index(name) + 1] if name in a else default


def add(a):
    path = a[0]
    date = opt(a, "--date")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        sys.exit("--date YYYY-MM-DD is required (the publication date)")
    body = open(path, encoding="utf-8").read().strip() + "\n"
    m = re.search(r"^#\s+(.+)$", body, re.M)
    title = opt(a, "--title") or (m.group(1).strip() if m else "")
    if not title:
        sys.exit("no '# ' heading in the draft; pass --title")
    if m and not opt(a, "--title"):
        body = (body[: m.start()] + body[m.end():]).strip() + "\n"
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    rows = load()
    for r in rows:                      # same title already stored under Substack's slug
        if r["title"].strip().lower() == title.lower():
            slug = r["slug"]
    row = put(rows, date, "newsletter", opt(a, "--audience", "only_paid"), title, opt(a, "--subtitle"), slug, body,
              "full", "final-draft")
    save(rows)
    print("added %s | %s | %s words" % (row["date"], row["title"], row["words"]))


def reindex():
    """Rebuild index.csv from the headers of the files in ./issues."""
    rows = []
    for name in sorted(os.listdir(ISSUES)):
        if not name.endswith(".md"):
            continue
        t = open(os.path.join(ISSUES, name), encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---\n", t, re.S)
        if not m:
            print("no header, skipped:", name)
            continue
        r = {k: "" for k in FIELDS}
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            v = v.strip()
            if v.startswith('"') and v.endswith('"'):
                v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
            if k.strip() in r:
                r[k.strip()] = v
        r["file"] = "issues/" + name
        r["date"] = r["date"] or name[:10]
        r["words"] = str(len(t[m.end():].split()))
        rows.append(r)
    save(rows)
    print("index rebuilt: %d issues, latest %s" % (len(rows), rows[-1]["date"] if rows else "-"))


def show(n):
    for r in load()[-n:][::-1]:
        print("%s | %-10s | %s | %s" % (r["date"], r["type"], r["title"], r["subtitle"]))


def search(words):
    ws = [w.lower() for w in words]
    for r in load()[::-1]:
        t = open(os.path.join(HERE, r["file"]), encoding="utf-8").read().lower()
        c = [t.count(w) for w in ws]
        if all(c):
            print("%s | %s | hits %s" % (r["date"], r["title"], "+".join(map(str, c))))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "import-export":
        import_export(a[1])
    elif a[0] == "add":
        add(a[1:])
    elif a[0] == "reindex":
        reindex()
    elif a[0] == "list":
        show(int(a[1]) if len(a) > 1 else 8)
    elif a[0] == "search":
        search(a[1:])
    else:
        sys.exit(__doc__)
