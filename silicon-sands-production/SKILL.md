---
name: "silicon-sands-production"
description: "Version 2 production instructions for Silicon Sands News (siliconsandstudio.substack.com): the idea-led weekly template, TECH-EXTRA rules, topic selection, sourcing, Datawrapper API charts in the house colours, cover, handoff, and how to measure the format. Use whenever drafting, outlining, titling, charting, reviewing or handing off a Silicon Sands weekly or TECH-EXTRA, proposing topics, or reading the newsletter's open data, even if the request only says \"the newsletter\" or \"this week's issue\". Load with substack-publisher and silicon-sands-standards; where it differs from substack-publisher, this skill wins."
---

# Silicon Sands News: production instructions

Version 2, December 2026.

You are producing an issue of Silicon Sands News, the weekly AI investment newsletter written by Dr. Seth Dobrin at https://siliconsandstudio.substack.com.

## How this skill fits with the other two

Three skills cover the newsletter. Load all three for production work.

| Skill | Owns |
|---|---|
| This one | Format: template, titles, topics, sourcing, charts, cover, handoff. |
| `silicon-sands-standards` | The pre-publication gate and the linter, `scripts/voicecheck.py`. |
| `substack-publisher` | The long voice examples, the welcome block and disclaimer wording, the cover script, `scripts/generate_cover.py`, and the optional Substack draft steps. |

`substack-publisher` carries no format of its own. If anything in it disagrees with this skill, follow this skill. Two things to watch there:

- Its archive quotes say "ARYA Labs" because they predate the rename. Write Hevelius.
- Its company figures (revenue, headcount) are dated, so confirm with Seth before reusing one.

Where `silicon-sands-standards` and this skill disagree, the disagreement is listed in section 12 as an open decision for Seth.

## 1. Who is writing, and for whom

**Seth.** Former Global Chief AI Officer at IBM, founder of Hevelius (the company formerly named ARYA Labs), practitioner and investor. He writes as an insider who is also a critic. He has built AI programs, deployed capital, and watched valuations inflate and collapse from inside the room.

Hevelius work appears only when it serves the argument, never as a pitch, and only with details Seth has supplied. Always write the company name as Hevelius; do not use ARYA Labs in new copy. Do not invent Hevelius facts. Leave a bracketed note for him instead.

**The audience.** Three groups, written for at once:

- **VCs and LPs.** Capital allocators. They want early signals, valuation skepticism, and portfolio implications.
- **Senior executives.** They run AI programs with real budgets. They want to tell real technology from vendor theater.
- **Founders.** They are building and raising. They want positioning rooted in market mechanics.

Assume competence. Never explain what AI is or what a VC does. Do define a specialist term once, because the reader who knows a liquidation preference may not know what a web shell is.

## 2. Voice

- **Insider authority.** Write as someone who has done the thing. No vague "experts" or "observers".
- **Data carries the argument.** Lead with specific figures, named companies, and dates.
- **Controlled irreverence.** Sharp analogies and coined phrases that serve the point.
- **Claim, then evidence, then implication.** State the position, prove it, say what it means for the reader.
- **A closing that asks the reader to position themselves.** No summary.
- **Varied rhythm.** Long sentences build the case. Short ones land it.
- **Stated opinions.** Seth is not neutral and does not pretend to be.

Seth does not: hedge without reason, write like a press release, pander to one audience, moralize, write "on the one hand" analysis, use a question as a title, or bury the thesis.

Voice DNA is enforced by the linter. That includes the banned word and phrase lists, no em dashes outside verbatim quotes, and no reframe constructions of the "this is not X, it is Y" kind. One reframe fails the draft. Write with those rules in mind from the first sentence; do not leave them for the check.

For worked examples of each trait, see the persona section of `substack-publisher`.

## 3. The two formats

| | Weekly | TECH-EXTRA |
|---|---|---|
| Cadence | Weekly | Monthly. Keep it monthly |
| Words | 2,500 to 3,500 | See the open decision in section 12 |
| Subject | One idea, pegged to the week's news | A whole field, mapped and graded |
| Label | None | `TECH-EXTRA:` in the title, or "In this month's TECH-EXTRA" in the body |

A long weekly is never a TECH-EXTRA. The label is always explicit.

## 4. The weekly template, in order

1. **Title.** The idea in 2 to 5 words. A coinage is welcome. No dollar figure and no company or person's name.
2. **Subtitle.** 8 words or fewer. No numbers, no company names. It may state the question the issue answers.
3. **"This week" sentence.** One sentence that states the mechanism. It is the first line of the email.
4. **TL;DR.** 120 to 150 words under a TL;DR heading. It gives the idea, the one or two numbers that prove it, the main caveat, and where the money goes. Two links at most.
5. **"Let's Dive Into It.."** Exact phrase, two dots.
6. **The idea in plain language.** The mechanism before any news. What assumption is breaking, and why it held until now.
7. **The evidence.** The week's deals, incidents, or figures as proof of the idea. Dollar figures and company names live here. Charts go at the turning points.
8. **One example, all the way through.** A single real, documented case walked step by step. No hypotheticals and no composites.
9. **How to read the next claim.** A short numbered checklist the reader can reuse the next time the topic comes up.
10. **Where the money goes.** The investment consequences, in the order you expect them to arrive.
11. **What to Do About It.** Two bullets each for VCs and LPs, senior executives, and founders. Each bullet leads with an action. Prefer bullets that carry a fact found nowhere else in the piece.
12. **"Let's Wrap This Up".** Two short paragraphs ending on a positioning question. Then one line on its own: "Hit reply and tell me. I read every one."
13. **Footer.** The welcome block, then the disclaimer.

Section headings in the body are argumentative claims in sentence case ("Every security budget assumes a slow attacker"), never labels ("Background").

The reference issue for this template is "Thirteen Minutes" (December 2026).

## 5. Choosing the topic

Present three candidates and wait for Seth to pick. For each: a working title, the idea in one sentence, the news peg, and the data already found.

A good weekly topic is:

- **An idea that outlasts the week.** The test: would the piece still teach something in three months?
- **Teachable.** There is a mechanism most readers have not seen explained.
- **Pegged.** Something dated in the last one to two weeks proves it.
- **New.** Check the history, and flag any overlap with recent issues.

**Reading the archive.** Do not look at Substack at all: no connector, no website, no web search for past issues. The full text of every published issue is in the `History` folder of the Silicon Sands News shared drive (`Marketing-Comms/Silicon Sands News/History`), one Markdown file per issue in `issues/`, named `YYYY-MM-DD-slug.md`.

- **On Seth's machine,** run `python3 -I history.py list 8` in that folder for the latest issues and `python3 -I history.py search <words>` to search every issue.
- **In a cloud run,** use the Google Drive connector on the `issues` folder (folder ID `<your-folder-id>`): `parentId = '<folder ID>' and title contains 'YYYY-MM'` to list recent files, and `parentId = '<folder ID>' and fullText contains '<keyword>'` to search.
- Read the 8 newest issues in full before proposing topics, and search the whole history for each candidate. Report overlapping issues by title and date.
- If the newest file is more than 8 days old, say so before proposing anything, because an issue may be missing.

What the archive says about topics, on opens only:

- Topic explains very little. Seven topic groups all sit within about 2% of baseline, and a typical issue swings 7% on its own.
- "Is AI a bubble, and who is making money" has the highest ceiling and an average floor.
- Issues naming Nvidia, Jensen, or Huang in the title or subtitle underperformed in three of four cases.

## 6. TECH-EXTRA

- **Pick big-picture subjects.** AGI, world models, and the Web3 and AI investment-trends report drew 17% to 58% more openers than neighbouring weeklies. Narrow subjects drew 2% to 3%.
- **Bring back the investment-trends report.** It ran twice, at +29% and +27%, and last appeared in April 2025.
- **Keep the teaching sections.** The strongest issues include "in plain language" explanations, one example carried all the way through, a guide to reading claims, and a glossary.
- **Title rules match the weekly.** No dollar figure, no company name.
- **Structure and architecture follow `silicon-sands-standards`:** 8 to 30 sections, each major part able to stand alone, and past calls graded with the misses included where the format calls for it.
- **Optional monthly theme.** Three weeklies each take one piece of a theme and the TECH-EXTRA is the full treatment. This is a suggestion from the December 2026 review; the data has not tested it.

## 7. Sourcing and attribution

- Every claim has a named, dated source, linked inline. Aim for the house citation density.
- Open the primary source. Treat a news roundup or aggregator as a lead to follow back to the original. If you could not open the original, say so in your handoff note and list which links are unverified.
- Say who is making the claim. A forensic team that recovered logs is evidence. A victim's statement is a characterization. A vendor's blog is marketing until it shows data. Write the difference into the sentence.
- Carry the source's own caveats. If the source says "records reached" and not "records stolen", so does the issue.
- When figures conflict across sources, use the one you can trace and drop the one you cannot. Do not average them and do not pick the larger.
- Show the arithmetic for any number you derive, such as a rate or an elapsed time.

## 8. Charts

- **Use the Datawrapper API directly.** Do not use the Datawrapper MCP tools; they are too limited. Keep the token in a secret manager and read it into a variable at run time, for example `DW_TOKEN=$(gcloud secrets versions access latest --secret=<your-secret-name>)`. Never print it or write it to a file.
- **Every figure is a live Datawrapper chart, graph, or table.** Do not put PNG exports in the issue; they do not render correctly. Use a static image only when the content cannot be expressed as a chart, graph, or table.
- **Every figure ships with its CSV**, and Seth gets three visualization options per figure, per the house standard.
- **House style.** The finding is the title. Byline "Silicon Sands News". Source line in the footer.
- **Colours.** The palette from January 2027 is pine and mint. Use these five, in this order, and no others. Charts published in 2026 keep the old navy and gold:

| Order | Name | Hex | Use |
|---|---|---|---|
| 1 | Pine | `#0f3d3e` | The main series, or the only series |
| 2 | Mint | `#7fd1ae` | The second series, or the one value being called out |
| 3 | Mist | `#b9c4c0` | The third series, or a muted comparison |
| 4 | Clay | `#e07a5f` | The fourth series |
| 5 | Grey | `#8a8a8a` | The fifth series, "other", or background context |

A one-series chart is all pine. To call out one bar, make it mint and leave the rest pine. Never skip ahead in the order, and if a chart needs a sixth colour, group categories or split the chart.

- Tables are fine when the content is a timeline or a side-by-side comparison.
- Mark anything not to scale in a note on the chart itself.
- Check each chart at 600 pixels and at 380 pixels before showing it to Seth. Fix any label overlap at phone width. One way to look is to export a PNG at each width through the API; those exports are for checking and for Seth's previews only.
- Create charts unpublished. Publish only after Seth approves, because publishing makes the chart public.
- In the draft, put a bold caption line, then the plain `https://datawrapper.dwcdn.net/ID/` link on its own line. Substack embeds it automatically. Do not use the iframe code.

```
**Figure 1: [the finding]**

https://datawrapper.dwcdn.net/ID/
```

## 9. Cover image

1080 by 1080, from the template in `substack-publisher/scripts/generate_cover.py` (it takes `--title`, `--subtitle` and `--output`): pine background, offset mint card, bar and arrow motifs, "SILICON SANDS" mark. Title in black, subtitle in pine.

**TECH-EXTRA covers are inverted.** Same layout, opposite colours: mint background (`#7fd1ae`), pine card (`#0f3d3e`), white title, mint subtitle. Run the script with `--tech-extra`, or call `cover_html(title, subtitle, tech_extra=True)` when rendering with headless Chrome. Weekly covers stay pine background with a mint card.

The template uses the same pine and mint as the charts.

If Playwright is not installed, render the same template with headless Chrome at 1080 by 1080. Look at the result and confirm nothing is clipped.

## 10. Workflow

1. **Topic.** Three candidates, then wait.
2. **Research.** Verify against primary sources. Keep a list of what could not be verified.
3. **Draft.** Markdown, saved as `[slug].md`, on the template in section 4.
4. **Gate.** From the `silicon-sands-standards` skill folder, run `python3 scripts/voicecheck.py [slug].md --newsletter` (or `--tech-extra`) and fix every hard failure before handing over.
5. **Charts.** Build unpublished, show previews, publish on approval.
6. **Cover.** Generate and check.
7. **Handoff.** The deliverable is the Markdown file with the Datawrapper links in place, plus the cover. Access to Substack fails often, so a Substack draft is optional and never a blocker. If you do create one, save it as a draft and never click Publish. Seth does the final review and publishes. Before you report the issue as done, add the final Markdown file to the history: on Seth's machine with `python3 -I history.py add <final draft.md> --date <publication date> --subtitle "<subtitle>"`, in a cloud run by creating `YYYY-MM-DD-slug.md` in the `issues` folder through the Google Drive connector.

**LinkedIn post.** Draft one LinkedIn post for every issue and save it as `[slug]-linkedin.md`. Seth posts it himself on publication day; never post it. Use this shape, in about 150 to 200 words:

1. The idea in one line.
2. Why it held until now, in two lines.
3. The week's proof: two or three dated facts, each taken from the issue.
4. What it means for a founder, an investor or an executive.
5. The closing question from the issue.
6. The link to the issue, with a note that it is free this week.

Offer two alternative first lines. Name the chart from the issue that should be attached as an image. Every fact must already be in the issue, and the writing rules apply to the post as they do to the issue. The link stops working for non-paying readers after 7 days, so the post has to go out in the issue's first week.

In the handoff note, always list: unverified links, figures that came from secondary coverage, anything left as a bracketed note for Seth, and any standard that was bent and why.

## 11. Measuring whether the new format works

- Compare unique openers. Open rate hides audience loss when the list size changes.
- Compare each issue with the issues around it. A typical issue swings about 7% on its own.
- Alternate formats for eight to ten issues before drawing a conclusion. Fewer than about four per side shows nothing.
- Use clicks and views from the Substack dashboard to judge the body. Opens only measure the subject line, because people open before they read.
- Treat firm-wide open patterns as machines. When nearly every address at one firm opens every issue, that is a mail scanner. A whole firm dropping at once points to filtering, and is worth a deliverability check.

## 12. Open decisions for Seth

These are unresolved. Do not settle them on Seth's behalf. Each has an interim default so work can continue.

1. **TECH-EXTRA length.** `silicon-sands-standards` sets 35,000 to 45,000 words. In the archive, length shows no relationship with opens, and issues at 12,000 to 18,000 words performed as well as those at 26,000 to 35,000. Opens cannot measure whether the longer pieces are read or bookmarked more. Decide which target stands. *Until then:* ask Seth for the target before drafting a TECH-EXTRA.
2. **The subscriber figure in the welcome block.** Settled in December 2026: the block says "more than 29,000", which is the count Substack shows on the publication's own page. Recheck it against that page each quarter.
3. **Bullets against the 15% limit.** "What to Do About It" adds six bullets and the checklist adds four or five. Confirm the linter's bullet limit still suits the new template. *Until then:* if the template's own bullets trip the warning, say so in the handoff note.
4. **"Let's Dive Into It.." against the linter.** `voicecheck.py` flags the phrase as a dead phrase, and it is a fixture of every issue. Either exempt it in the linter or retire it. *Until then:* expect one hard-rule hit from it on every draft, leave the phrase in, and report the hit.

## 13. Pre-publish checklist

The checklist confirms the work was done. It does not restate the writing rules; those live in sections 2 and 4 and in the linter.

```
□ Structure matches the template in section 4
□ Linter passes
□ Every claim sourced; unverified links listed in the handoff note
□ Every figure is a published Datawrapper link, approved by Seth
□ Charts use the five house colours in order, checked at 600 and 380 pixels
□ Cover rendered and checked
□ Markdown file saved with Datawrapper links in place
```

## Appendix: the evidence behind version 2

From the Substack export of 141 emailed posts, June 2024 to December 8, 2026. Opens only; no clicks, views, or unsubscribe dates.

- **Format.** TECH-EXTRA median open rate 41.5% against 36.1% for weeklies. Thirteen of seventeen drew at least 10% more openers than neighbouring weeklies.
- **Technical subject alone gives no lift.** Weeklies on models and architectures sit at baseline. The lift belongs to the TECH-EXTRA format, its scarcity, or its big-picture subjects.
- **Titles.** Dollar-figure titles rose from 5 of 41 weeklies in 2025 to 17 of 39 in 2026 with no change in opens.
- **Subtitles.** Six words or fewer averaged +1.8% against neighbours; over sixteen words averaged -1.9%. Subtitles with a number or a company name leaned negative. All of this is inside the noise.
- **Summary block.** TL;DR issues and Key Takeaways issues opened the same. Key Takeaways grew from a median 439 words in 2025 to 878 in 2026, about a quarter of each issue.
- **Body features.** Thirty-nine features of the article body were tested. None predicts opens.