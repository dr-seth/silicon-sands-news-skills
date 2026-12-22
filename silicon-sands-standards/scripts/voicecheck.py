#!/usr/bin/env python3
"""
voicecheck.py - Voice DNA linter for Silicon Sands News drafts and long-form manuscripts.

Checks a draft against the Voice DNA rules: banned vocabulary (3A), dead phrases (3B),
dead transitions (3C), engagement bait (3D), hype (3E), reframe constructions (3F),
em dashes, and the AI-pattern guide in section 4.

Usage:
    python3 voicecheck.py draft.md
    python3 voicecheck.py draft.md --newsletter     # SSN weekly (2,500-3,500 words)
    python3 voicecheck.py draft.md --tech-extra     # SSN TECH-EXTRA (35,000-45,000 words)
    python3 voicecheck.py draft.md --manuscript     # book-length, per-chapter drift
    python3 voicecheck.py draft.md --quiet          # counts only, no line detail

Long formats (--tech-extra, --manuscript) add a per-section drift table. At 40,000
words a raw violation count tells you almost nothing; the useful signal is which
section drifted, so that table is where to look first.

Exit code is 1 if any hard-rule violation is found, so it can gate a commit hook.

Skips headings, tables, code fences, URL-bearing citation lines, and anything inside
double quotation marks, since verbatim quoted material can't be edited.
"""
import re, sys, statistics, collections

BANNED_3A = """delve realm harness unlock tapestry paradigm cutting-edge revolutionize intricate intricacies
showcasing crucial pivotal surpass meticulously vibrant unparalleled leverage synergy innovative game-changer
testament commendable meticulous boast groundbreaking foster showcase enhance holistic garner
accentuate pioneering trailblazing unleash versatile transformative redefine seamless optimize scalable robust
breakthrough empower streamline frictionless elevate adaptive effortless data-driven insightful proactive
mission-critical visionary disruptive reimagine unprecedented intuitive leading-edge synergize democratize
accelerate state-of-the-art dynamic immersive predictive transparent proprietary integrated plug-and-play
turnkey future-proof paradigm-shifting supercharge enduring interplay valuable captivate landscape underscore
highlight emphasize align plainest honest plainly""".split()

BANNED_3B = [
 (r"in today'?s\b","In today's..."), (r"it'?s important to note","It's important to note"),
 (r"it'?s worth noting","It's worth noting"), (r"\bin order to\b","In order to"),
 (r"I'?d be happy to help","I'd be happy to help"), (r"\bstraightforward\b","Straightforward"),
 (r"let'?s (?:dive in|explore|unpack)","Let's dive in/explore/unpack"), (r"delve into","Delve into"),
 (r"at the end of the day","At the end of the day"), (r"moving forward","Moving forward"),
 (r"to put this in perspective","To put this in perspective"),
 (r"what makes this particularly interesting","What makes this particularly interesting"),
 (r"the implications here are","The implications here are"), (r"in other words","In other words"),
 (r"it goes without saying","It goes without saying"), (r"in plain english","In plain English"),
 (r"plain-english version","The plain-English version"), (r"\bnobody\b","nobody"),
 (r"most people don'?t realize","most people don't realize"),
 (r"in this (?:article|chapter|book),? I will","In this chapter I will"),
]
BANNED_3C = [(r"\bfurthermore\b","Furthermore"),(r"\badditionally\b","Additionally"),(r"\bmoreover\b","Moreover"),
 (r"that (?:said|being said)","That said"),(r"with that in mind","With that in mind"),
 (r"it is also worth mentioning","It is also worth mentioning"),(r"on top of that","On top of that")]
BANNED_3D = [(r"let that sink in","Let that sink in"),(r"read that again","Read that again"),
 (r"\bfull stop\b","Full stop"),(r"this changes everything","This changes everything"),
 (r"are you paying attention","Are you paying attention")]
BANNED_3E = [(r"\bsupercharge","Supercharge"),(r"\b10x your\b","10x your"),(r"game-?changer","Game-changer")]
COPULATIVE = [(r"\bserves as\b","serves as"),(r"\bstands as\b","stands as"),(r"\bmarks a\b","marks a"),
 (r"\brepresents an?\b","represents a"),(r"\bboasts an?\b","boasts a"),(r"\bholds the distinction\b","holds the distinction")]
PUFFERY = [(r"\ba pivotal moment\b","a pivotal moment"),(r"\bmarking a significant\b","marking a significant"),
 (r"\bsetting the stage for\b","setting the stage for"),(r"\ba key turning point\b","a key turning point"),
 (r"\bin the evolution of\b","in the evolution of")]
PARTICIPLE = r",\s(?:highlighting|underscoring|emphasizing|showcasing|reflecting|demonstrating|signaling|marking|reinforcing|illustrating|contributing)\s"
META = [(r"in this (?:section|chapter),? (?:we|I) will","meta commentary"),(r"let me walk you through","meta commentary"),
 (r"here'?s a comprehensive overview","meta commentary")]
CUTOFF = [(r"as of my last update","cutoff disclaimer"),(r"based on available information","cutoff disclaimer"),
 (r"while specific details are limited","cutoff disclaimer")]
LEAKAGE = [(r"I hope this helps","chat leakage"),(r"would you like me to","chat leakage"),
 (r"^(?:Certainly|Of course|Great question)[!,]","chat leakage")]
REFRAME = [
 (r"[^.!?]*\bis(?:n't| not)\b[^.!?]{3,90}?[.]\s*(?:It|It's|This is|That is)\b[^.!?]{3,100}?[.!?]","isn't X. It's Y"),
 (r"[^.!?]*\bare(?:n't| not)\b[^.!?]{3,90}?[.]\s*(?:They|They're|These are)\b[^.!?]{3,100}?[.!?]","aren't X. They're Y"),
 (r"[^.!?]*\bwas(?:n't| not)\b[^.!?]{3,90}?[.]\s*(?:It was|It's)\b[^.!?]{3,100}?[.!?]","wasn't X. It was Y"),
 (r"[^.!?]*\bnot (?:a|an|the|about|because|just|only)\b[^.!?]{3,90}?,\s*but\b[^.!?]{3,90}?[.!?]","not X, but Y"),
 (r"[^.!?]*\bnot only\b[^.!?]{3,80}?\bbut also\b[^.!?]{3,80}?[.!?]","not only X but also Y"),
 (r"\bLess [a-z]+, more [a-z]+","Less X, more Y"),
 (r"\bStop [a-z]+ing[^.!?]{2,50}?\.\s*Start\b","Stop X. Start Y"),
 (r"\bThe question isn'?t\b[^.!?]{2,90}?\bThe question is\b","The question isn't X"),
]

SPLIT = re.compile(r'(?<=[.!?])["\')\]]*\s+(?=["\(\[]?[A-Z0-9])')
HEDGE = (r"\bI think\b|\bprobably\b|\bmaybe\b|\bI'd (?:argue|note|treat|guess|say|bet|expect)\b|"
         r"\bI suspect\b|\bmy (?:read|guess|best guess|bet)\b|\bI don't think\b|\blooks? to me\b|"
         r"\bseems? to me\b|\bI expect\b|\blikely\b|\bmight\b|\bI'm not (?:sure|certain)\b|"
         r"\bhard to say\b|\bkinda\b")

# 3G: substitutes for banned items, grouped by the job the phrase does. Reported for review, never a hard
# failure, because some of these words are legitimate in context ("critical infrastructure").
SUBSTITUTES = [
 (r"here'?s the (?:catch|kicker|deal|rub)\b", "announcer"), (r"\bthe (?:reality|truth) is\b", "announcer"),
 (r"\bthe (?:key|main) (?:point|takeaway)\b", "announcer"), (r"\bthe bottom line\b", "announcer"),
 (r"\bthe upshot\b", "announcer"), (r"\bwhat this means\b", "announcer"), (r"\bhere'?s why\b", "announcer"),
 (r"\bconsider this\b", "announcer"), (r"here'?s the thing", "announcer"),
 (r"\b(?:put simply|simply put)\b", "translator"), (r"\bin (?:simple|plain|layman'?s) (?:terms|english|language)\b", "translator"),
 (r"\bplain-english\b", "translator"), (r"\b(?:boiled|stripped) down\b", "translator"),
 (r"\bthe short version\b", "translator"), (r"\bthink of it (?:as|like)\b", "translator"),
 (r"(?:^|[.!?]\s)in short\b", "translator"), (r"\b(?:on|in) one line\b", "translator"),
 (r"\b(?:frankly|candidly|admittedly)\b", "sincerity marker"), (r"\bto be (?:clear|fair)\b", "sincerity marker"),
 (r"\blet'?s be real\b", "sincerity marker"), (r"\btruth be told\b", "sincerity marker"),
 (r"\bmake no mistake\b", "sincerity marker"),
 (r"\b(?:critical|vital|essential|fundamental|profound|remarkable|striking|notable|significant)(?:ly)?\b", "importance word"),
 (r"(?:^|[.!?]\s)(?:notice|note that|consider|picture this|think about|sit with that|look closely|look at where|remember)\b", "reader command"),
 (r"\bread that\b", "reader command"),
 (r"\brather than\b", "soft reframe"), (r"\binstead of\b", "soft reframe"), (r"\bmore than just\b", "soft reframe"),
 (r"\bgoes beyond\b", "soft reframe"), (r"\bthe real (?:story|question|issue)\b", "soft reframe"),
 (r"\bwhat actually matters\b", "soft reframe"), (r"\bfar from\b", "soft reframe"),
 (r"\bit turns out\b", "soft reframe"), (r"\bin reality\b", "soft reframe"),
 (r"\butiliz\w+", "inflated verb"), (r"\btap(?:s|ped|ping)? into\b", "inflated verb"),
 (r"\bcapitaliz\w+ on\b", "inflated verb"), (r"\bpav(?:e|es|ed|ing) the way\b", "inflated verb"),
 (r"\bopen(?:s|ed|ing)? the door\b", "inflated verb"), (r"\bdoubl(?:e|es|ed|ing) down\b", "inflated verb"),
 (r"\breshap\w+", "inflated verb"),
 (r"(?:^|[.!?]\s)(?:what'?s more|beyond that|plus|equally|notably|importantly|crucially|ultimately|in essence)\b", "connector"),
 (r"\bthe (?:result|reason|problem|catch|answer)\?", "drum roll"),
 (r"\bthat(?:'s| is) the (?:point|whole game)\b", "echo closer"), (r"\bthat changes the math\b", "echo closer"),
]

HARD = {"3A", "3B", "3C", "3D", "3E", "3F", "EMDASH"}

# word-count bands and expectations per publication format
FORMATS = {
    "newsletter": {"name": "SILICON SANDS NEWS (weekly)", "lo": 2500, "hi": 3500,
                   "sections": (0, 0), "figures": False, "drift": False, "level": "h2"},
    "tech-extra": {"name": "SILICON SANDS TECH-EXTRA (monthly)", "lo": 35000, "hi": 45000,
                   "sections": (8, 30), "figures": True, "drift": True, "level": "h2"},
    "manuscript": {"name": "MANUSCRIPT", "lo": 0, "hi": 0,
                   "sections": (0, 0), "figures": False, "drift": True, "level": "h1"},
}

# targets calibrated on the finished Reality Wins manuscript
TARGETS = {
    "median_sentence": (16, 28),
    "sd": (12, None),
    "pct_over_40w": (None, 22.0),
    "pct_under_10w": (10.0, None),
    "sentences_per_para": (None, 3.5),
    "contractions_per_1k": (8.0, None),
    "hedges_per_1k": (0.5, None),
}

LABELS = {"3G": "Substitutes (3G, review each)", 
    "3A": "Banned vocabulary",
    "3B": "Dead phrases",
    "3C": "Dead transitions",
    "3D": "Engagement bait",
    "3E": "Hype language",
    "3F": "Reframe constructions (FATAL)",
    "EMDASH": "Em dashes in prose",
    "COP": "Copulative avoidance (4J)",
    "4A": "Puffery (4A)",
    "4B": "Rule of three (4B)",
    "4C": "False ranges (4C)",
    "4E": "Meta commentary (4E)",
    "4F": "Participle padding (4F)",
    "4G": "Cutoff disclaimers (4G)",
    "4H": "Chat leakage (4H)",
}


def prose_lines(path):
    """Return [(lineno, text, section)] for editable prose only."""
    out, infence, innotes = [], False, False
    h1, h2, seen = "(top)", "(top)", collections.Counter()
    for i, l in enumerate(open(path, encoding="utf-8").read().split("\n")):
        s = l.strip()
        if s.startswith("```"):
            infence = not infence
            continue
        if infence:
            continue
        if l.startswith("# "):
            innotes = False
            h1 = l[2:].strip()
            h2 = h1
        if l.startswith("## ") and re.search(r"chapter notes|sources|references|citations", l, re.I):
            innotes = True
            continue
        if l.startswith("## "):
            innotes = False
            base = l[3:].strip()
            seen[base] += 1
            h2 = base if seen[base] == 1 else f"{base} ({seen[base]})"
        if innotes or l.startswith("#"):
            continue
        if s.startswith("|") or s == "---" or not s:
            continue
        if re.match(r"^\s*(?:\[\d+\]|\d+)\.\s.*https?://", s):
            continue
        out.append((i + 1, l, h1, h2))
    return out


def outside_quotes(l, pos):
    return l[:pos].count('"') % 2 == 0


def analyse(path, mode=None):
    P = prose_lines(path)
    counts = collections.Counter()
    hits = collections.defaultdict(list)

    def scan(groups, key):
        for i, l, _h, _s in P:
            for pat, label in groups:
                for m in re.finditer(pat, l, re.I):
                    if not outside_quotes(l, m.start()):
                        continue
                    counts[key] += 1
                    hits[key].append((i, label, " ".join(l[max(0, m.start() - 55):m.end() + 55].split())))

    for i, l, _h, _s in P:
        for w in BANNED_3A:
            suffix = "" if "-" in w else r"(?:s|es|d|ed|ing|ly|ment|ion|ions|ive|ility)?"
            for m in re.finditer(r"\b" + re.escape(w) + suffix + r"\b", l, re.I):
                if not outside_quotes(l, m.start()):
                    continue
                counts["3A"] += 1
                hits["3A"].append((i, w, " ".join(l[max(0, m.start() - 50):m.end() + 50].split())))

    scan(BANNED_3B, "3B"); scan(BANNED_3C, "3C"); scan(BANNED_3D, "3D"); scan(BANNED_3E, "3E")
    scan(REFRAME, "3F"); scan(COPULATIVE, "COP"); scan(PUFFERY, "4A")
    scan(META, "4E"); scan(CUTOFF, "4G"); scan(LEAKAGE, "4H"); scan(SUBSTITUTES, "3G")
    scan([(PARTICIPLE, "participle phrase")], "4F")
    scan([(r"\bfrom [a-z][a-z\- ]{3,28} to [a-z][a-z\- ]{3,28}\b", "from X to Y")], "4C")

    for i, l, _h, _s in P:
        n = l.count("\u2014")
        if n:
            counts["EMDASH"] += n
            hits["EMDASH"].append((i, "em dash", " ".join(l.split())[:110]))
        counts["4B"] += len(re.findall(r"\b\w+, \w+,? and \w+\b", l))

    S, para = [], []
    for i, l, _h, _s in P:
        s = [x for x in SPLIT.split(l) if len(x.split()) > 2]
        if s:
            para.append(len(s))
        S += [len(x.split()) for x in s]

    text = " ".join(l for _, l, _h, _s in P)
    w = max(len(text.split()), 1)
    stats = {
        "words": w,
        "median_sentence": statistics.median(S) if S else 0,
        "sd": round(statistics.pstdev(S), 1) if S else 0,
        "pct_over_40w": round(sum(1 for x in S if x > 40) * 100 / len(S), 1) if S else 0,
        "pct_under_10w": round(sum(1 for x in S if x < 10) * 100 / len(S), 1) if S else 0,
        "sentences_per_para": round(statistics.mean(para), 1) if para else 0,
        "pct_para_over_3": round(sum(1 for p in para if p > 3) * 100 / len(para), 1) if para else 0,
        "contractions_per_1k": round(len(re.findall(r"\b\w+'(?:t|s|re|ve|ll|d|m)\b", text)) * 1000 / w, 1),
        "hedges_per_1k": round(len(re.findall(HEDGE, text, re.I)) * 1000 / w, 1),
        "first_person_per_1k": round(len(re.findall(r"\bI\b|\bmy\b|\bme\b", text)) * 1000 / w, 1),
        "second_person_per_1k": round(len(re.findall(r"\byou\b|\byour\b", text)) * 1000 / w, 1),
        "conj_openers_per_1k": round(len(re.findall(r"(?:^|(?<=[.!?]) )(?:And|But|So|Like)\s", text)) * 1000 / w, 1),
    }

    fmt = FORMATS.get(mode)
    pub = {}
    if fmt:
        raw = open(path, encoding="utf-8").read()
        bullets = len([l for _, l, _h, _s in P if re.match(r"^\s*[-*]\s", l)])
        heads = re.findall(r"^##\s+(?!#)(.+)$", raw, re.M)
        pub = {"format": fmt["name"], "word_count": w}
        if fmt["lo"]:
            pub["target_band"] = f"{fmt['lo']:,}-{fmt['hi']:,}"
            pub["in_band"] = fmt["lo"] <= w <= fmt["hi"]
        pub["has_wrap_up"] = bool(re.search(r"^#+\s*Let's Wrap This Up", raw, re.M | re.I))
        pub["inline_citations"] = len(re.findall(r"\(\[[^\]]+\]\[\d+\]\)|https?://", raw))
        pub["citations_per_1k"] = round(pub["inline_citations"] * 1000 / w, 1)
        pub["sections"] = len(heads)
        pub["bullet_lines"] = bullets
        pub["bullet_pct"] = round(bullets * 100 / max(len(P), 1), 1)
        if fmt["figures"]:
            pub["figure_refs"] = len(re.findall(r"(?:^|\s)(?:Figure|Fig\.)\s*\d+", raw))
            pub["csv_refs"] = len(re.findall(r"\.csv\b", raw, re.I))

    # per-section drift: only meaningful on long documents
    drift = []
    if fmt and fmt["drift"]:
        by = collections.OrderedDict()
        lvl = fmt.get("level", "h2")
        for i, l, h1, h2 in P:
            by.setdefault(h1 if lvl == "h1" else h2, []).append(l)
        FRONT = re.compile(r"^(?:HALF TITLE|TITLE PAGE|COPYRIGHT|DEDICATION|TABLE OF CONTENTS|"
                           r"ABOUT THE AUTHOR|ACKNOWLEDG|AUTHOR'S NOTE|EPIGRAPH|COLOPHON|INDEX)", re.I)
        for sec, lines in by.items():
            if FRONT.match(sec):
                continue
            t = " ".join(lines)
            sw = len(t.split())
            if sw < 400:
                continue
            ss = [len(x.split()) for x in SPLIT.split(t) if len(x.split()) > 2]
            if not ss:
                continue
            v = 0
            for pat, _lab in REFRAME:
                v += len(re.findall(pat, t))
            for word in BANNED_3A:
                sfx = "" if "-" in word else r"(?:s|es|d|ed|ing|ly|ment|ion|ions|ive|ility)?"
                v += len(re.findall(r"\b" + re.escape(word) + sfx + r"\b", t, re.I))
            drift.append({
                "section": sec, "words": sw,
                "median": statistics.median(ss),
                "over40": round(sum(1 for x in ss if x > 40) * 100 / len(ss)),
                "contr": round(len(re.findall(r"\b\w+'(?:t|s|re|ve|ll|d|m)\b", t)) * 1000 / sw, 1),
                "hedge": round(len(re.findall(HEDGE, t, re.I)) * 1000 / sw, 1),
                "viol1k": round(v * 1000 / sw, 1),
            })

    return counts, hits, stats, pub, drift


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    path = args[0]
    mode = None
    for k in FORMATS:
        if f"--{k}" in sys.argv:
            mode = k
    quiet = "--quiet" in sys.argv

    counts, hits, stats, pub, drift = analyse(path, mode)
    w = stats["words"]

    print(f"\n=== VOICE DNA CHECK: {path} ===")
    if mode:
        print(f"    format: {FORMATS[mode]['name']}")
    print()

    print(f"{'RULE':34}{'HITS':>6}{'PER 1K':>9}")
    print("-" * 49)
    fails = 0
    for k in ["3F", "EMDASH", "3A", "3B", "3C", "3D", "3E", "3G", "COP", "4A", "4B", "4C", "4E", "4F", "4G", "4H"]:
        n = counts.get(k, 0)
        flag = "  FAIL" if (n and k in HARD) else ""
        if n and k in HARD:
            fails += n
        print(f"{LABELS[k][:34]:34}{n:>6}{round(n * 1000 / w, 2):>9}{flag}")

    print(f"\n{'RHYTHM & VOICE':34}{'':>6}{'TARGET':>9}")
    print("-" * 49)
    for k, v in stats.items():
        note = ""
        if k in TARGETS:
            lo, hi = TARGETS[k]
            if lo is not None and v < lo:
                note = f"  LOW (>={lo})"
            elif hi is not None and v > hi:
                note = f"  HIGH (<={hi})"
        print(f"  {k:32}{v:>6}{note}")

    if pub:
        print(f"\n{'PUBLICATION':34}")
        print("-" * 49)
        for k, v in pub.items():
            if k == "format":
                continue
            print(f"  {k:32}{str(v):>6}")
        f = FORMATS[mode]
        if f["lo"] and not pub.get("in_band"):
            d = pub["word_count"] - (f["hi"] if pub["word_count"] > f["hi"] else f["lo"])
            print(f"  ** {abs(d):,} words {'over' if d > 0 else 'under'} the {f['lo']:,}-{f['hi']:,} band **")
        if not pub["has_wrap_up"]:
            print("  ** missing 'Let's Wrap This Up' **")
        if pub["bullet_pct"] > 15:
            print("  ** bullet-heavy: house style is prose-dominant **")
        lo_s, hi_s = f["sections"]
        if lo_s and not (lo_s <= pub["sections"] <= hi_s):
            print(f"  ** {pub['sections']} sections, expected {lo_s}-{hi_s} for this length **")
        if f["figures"]:
            if pub.get("figure_refs", 0) == 0:
                print("  ** no figures referenced: TECH-EXTRA expects figures with CSV data **")
            elif pub.get("csv_refs", 0) < pub.get("figure_refs", 0):
                print(f"  ** {pub['figure_refs']} figures but {pub['csv_refs']} CSV references: each figure needs its data file **")
        if pub["citations_per_1k"] < 1.0:
            print("  ** thin citation density: house style is factual and verifiable only **")

    if drift:
        print(f"\n{'SECTION DRIFT':44}{'WORDS':>7}{'MED':>5}{'>40w':>6}{'CONTR':>7}{'HEDGE':>7}{'VIOL/1k':>9}")
        print("-" * 85)
        for d in drift:
            print(f"  {d['section'][:42]:42}{d['words']:>7}{d['median']:>5.0f}{d['over40']:>5}%"
                  f"{d['contr']:>7}{d['hedge']:>7}{d['viol1k']:>9}")
        meds = [d["median"] for d in drift]
        if len(meds) > 2 and max(meds) - min(meds) > 12:
            hi = max(drift, key=lambda x: x["median"])
            print(f"\n  ** rhythm split: '{hi['section'][:44]}' runs {hi['median']:.0f}-word median "
                  f"against a low of {min(meds):.0f} **")
        dry = [d for d in drift if d["hedge"] < 0.3]
        if dry and len(drift) > 2:
            print(f"  ** {len(dry)} section(s) with almost no hedging: "
                  f"{', '.join(d['section'][:30] for d in dry[:3])} **")
        loose = [d for d in drift if d["contr"] < 6]
        if loose and len(drift) > 2:
            print(f"  ** {len(loose)} section(s) reading formal (contractions below 6/1k) **")

    if not quiet:
        for k in ["3F", "EMDASH", "3A", "3B", "3C", "3D", "3E", "3G", "4E", "4F", "4G", "4H"]:
            if not hits.get(k):
                continue
            print(f"\n--- {LABELS[k]} ({counts[k]})")
            cap = 25 if w < 10000 else 40
            for ln, lab, ctx in hits[k][:cap]:
                print(f"  L{ln} [{lab}]: {ctx[:120]}")
            if len(hits[k]) > cap:
                print(f"  ... {len(hits[k]) - cap} more")

    print(f"\n{'PASS' if fails == 0 else f'{fails} hard-rule violations'}\n")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
