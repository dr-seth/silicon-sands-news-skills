---
name: silicon-sands-standards
description: Enforce the Silicon Sands News house standards and run pre-publication QA on a weekly issue or a monthly TECH-EXTRA. Checks word-count band, prose-dominance, figure and CSV pairing, three visualization options per figure, inline citation density, the "Let's Wrap This Up" close, no hypothetical case studies, and full Voice DNA compliance via a bundled linter. Use this whenever writing, reviewing, or preparing to publish anything for Silicon Sands News or siliconsandstudio.substack.com, including the weekly issue, a TECH-EXTRA deep dive, or a draft in progress. Trigger on phrases like check the newsletter, is this ready to publish, review the issue, does this meet our standards, run the pre-publish check, draft the TECH-EXTRA, or how long should this be. Complements substack-publisher, which owns research, drafting, charts, and posting; this skill owns the standards and the gate.
---

# Silicon Sands standards

Two formats, one set of standards. This skill covers what must be true before an issue ships, and the mechanical check that verifies it.

**Division of labor:** `substack-publisher` owns the production pipeline — topic research, persona and voice guidance, Datawrapper charts, cover images, Substack posting. This skill owns the format specs and the pre-publication gate. Use both.

## The two formats

| | Weekly | TECH-EXTRA |
|---|---|---|
| Cadence | Weekly | Monthly |
| Words | 2,500-3,500 | 35,000-45,000 |
| Register | Weekly take, read and act on now | Reference material, bookmarked and revisited |
| Structure | Single argument | Multi-part, each part standalone-viable |
| Label | none | `TECH-EXTRA:` in the title, or "In this month's TECH-EXTRA" in the body |

A long weekly is not a TECH-EXTRA. The label is always explicit. Don't reclassify by length.

**On the archive.** Earlier TECH-EXTRAs ran 8,000 to 20,000 words. The current standard is 35,000-45,000. If a piece is being modeled on an archive example, check the target with the author before assuming the older length applies.

## Standards that apply to both

**Factual and verifiable only.** Every claim traces to a named, dated source. No composite examples. No "imagine a company that..." Hypothetical case studies are out entirely; if the illustration didn't happen, it doesn't run.

**Inline citations.** Density on the finished manuscript ran about 12-13 per 1,000 words. Below 1 per 1,000 the piece isn't carrying its evidence.

**Prose-dominant.** Bullets only when the content genuinely resists paragraphs. Above roughly 15% bullet lines, the piece has drifted into deck-writing. Short paragraphs are the tool for readability, not lists.

**"Let's Wrap This Up"** as the closing section header. Occasional variants exist in the archive, but this is the default.

**Figures carry data.** Every figure ships with its CSV. Every figure gets three visualization options for the author to pick from. A figure with no data file behind it doesn't ship.

**Voice DNA applies in full.** Banned word list, banned phrases, no em dashes, no negative parallelism or reframe constructions, short paragraphs, varied rhythm, direct address, contractions.

## The gate

Run this before anything ships:

```bash
python3 scripts/voicecheck.py DRAFT.md --newsletter   # weekly
python3 scripts/voicecheck.py DRAFT.md --tech-extra   # TECH-EXTRA
```

Exit code 1 means a hard rule broke. Python 3, standard library, nothing to install.

The linter reports word-count band, wrap-up presence, citation density, bullet percentage, section count, figure-to-CSV pairing, every Voice DNA violation with line numbers, and rhythm statistics.

### Reading the result

**Reframe constructions are fatal.** One instance fails the draft. Report each with its line.

**Em dashes should be zero** outside verbatim quoted headlines.

**Read per-1k rates on TECH-EXTRA, not raw counts.** At 40,000 words, 80 banned-word hits is the same rate as 6 in a weekly. Raw counts at that length tell you nothing.

**Raw vocabulary counts overstate.** Check the context line before flagging. Terms of art (`alignment`, `robustness`, `leverage` as a noun, `predictive` in model-predictive control) are legitimate. On a 135,000-word manuscript the raw count was 378 and the real number was near 50.

**Section drift is where the finding usually is** on TECH-EXTRA. Read down the columns for one section that doesn't match its neighbours. Three warnings fire automatically: rhythm split, dry sections (hedging below 0.3/1k), and formal sections (contractions below 6/1k).

### Substitutes (3G)

A banned list fails in one predictable way: ban "crucial" and the draft says "critical"; ban "Here's the thing" and it says "Here's the catch". The ban is on the job the phrase does, and the list only shows examples of it.

The linter reports these under **Substitutes (3G)**. They are not hard failures, because some are legitimate in context ("critical infrastructure"). Read each hit and apply the test below.

| Family | The job it does | Fix |
|---|---|---|
| Announcers | Tells the reader a point is coming | Delete it. Start with the point |
| Translators | Promises a simpler version | Delete it and write the simple sentence |
| Sincerity markers | Claims candour | Delete it |
| Importance words | Asserts that something matters | Give the consequence: a number, a date, who loses money |
| Reader commands | Orders the reader to pay attention | State what you want them to see |
| Soft reframes | Knocks down a claim to set up the real one | Write the positive claim alone |
| Inflated verbs | Makes an ordinary action sound strategic | "use", "make", "get", "pay", "cut", plus the object |
| Connectors | Glues paragraphs that do not follow | Cut it, or use And, But, So |
| Drum rolls | Sets up a reveal | Say the result |
| Echo closers | Restates the paragraph as a slogan | End on the last fact |

**The test.** Delete the phrase and reread the sentence. If it still says the same thing, the phrase was filler. If it now says nothing, replace it with a fact. Never go looking for a synonym.

**Two checks the linter cannot do.** Read the first four words and the last four words of each paragraph, where substitutes collect. And rewrite any framing phrase or sentence shape that appears twice in the piece.

## Rhythm calibration

Targets, from the finished *Reality Wins* manuscript:

median sentence 23 words · SD 15.6 · 16% over 40 words · 16% under 10 · 3.0 sentences per paragraph · contractions 11.9/1k · hedges 0.8/1k

Standard deviation near the mean means real variation. Well below means metronome rhythm, which reads machine-made.

**Hedge rate is a distribution problem, not a total.** A book-wide 0.6/1k looked fine while seven chapters sat at zero. Check per section. Flat sections are asserting predictions at the same confidence as reported facts.

## TECH-EXTRA architecture

At 35,000-45,000 words, structure is the difference between reference material and a slog.

**8 to 30 sections.** Fewer and it's unnavigable; more and it's fragmented. The linter checks this.

**Multi-part organization.** Each major part should hold up as a standalone piece. A reader arriving from a search result for one part shouldn't need the other four.

**Taxonomic or serial structure.** TECH-EXTRAs map a whole field rather than analyzing one thing. Walk through the approaches, grade each, show the tradeoffs.

**Retrospective accountability**, where the format calls for it. The predictions TECH-EXTRA grades past calls honestly, including the misses. That accounting is part of the brand.

**Technical but approachable.** Depth without assuming the reader shares the author's specialization. Define a term once, use it consistently after. The audience knows what a liquidation preference is; they may not know what PagedAttention does.

Watch for register drift across a piece this long. The opening sections tend to run denser than the closing ones. The section drift table catches it.

## Pre-publish checklist

```
□ Word count inside band (2,500-3,500 weekly · 35,000-45,000 TECH-EXTRA)
□ TECH-EXTRA labeled explicitly, if applicable
□ Every claim sourced, named, dated
□ Zero hypothetical or composite examples
□ Citation density above 1 per 1,000 words
□ Bullet lines under 15%
□ "Let's Wrap This Up" present
□ Every figure has a CSV
□ Every figure has three visualization options
□ voicecheck exits 0
□ Zero reframe constructions
□ Zero em dashes outside verbatim quotes
□ No section reads dry (hedging) or formal (contractions) against the rest
```

## When a standard should bend

Say so rather than forcing it. A quote-heavy piece can run long on raw count while the authored prose sits inside the band. A technical section can legitimately need a list. The standards exist to catch drift, not to override the author's judgment about a specific piece.

What they shouldn't bend on: sourcing, hypothetical examples, and the fatal Voice DNA categories.
