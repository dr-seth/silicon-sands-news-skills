---
name: substack-publisher
description: "Voice reference and production assets for Silicon Sands News (siliconsandstudio.substack.com): Seth's persona and voice with archive examples, the fixed welcome block and disclaimer wording, the branded cover image script, and the optional Substack draft step. Use whenever writing, editing or publishing anything for Silicon Sands News, generating a cover image, or saving a Substack draft. The issue format, topic selection, sourcing, charts and workflow live in silicon-sands-production; always load that skill with this one."
---

# Silicon Sands News — Substack Publisher

**Silicon Sands News** is the weekly AI investment newsletter written by Dr. Seth Dobrin at https://siliconsandstudio.substack.com.

The newsletter covers the intersection of AI and investment — think unicorn valuations, market dynamics, funding trends, exit strategies, and the real economics behind AI companies. The publication describes itself as "The AI Investment Intelligence Layer."

## What this skill covers

The issue format lives in `silicon-sands-production`: the weekly template, titles and subtitles, TECH-EXTRA rules, topic selection, sourcing, charts, workflow and handoff. Load it before drafting anything. The pre-publication gate lives in `silicon-sands-standards`.

This skill keeps four things:

1. Seth's persona and voice, with examples from the archive.
2. The fixed wording: welcome block, disclaimer, byline.
3. The cover image spec and script.
4. The optional Substack draft step.

If anything here disagrees with `silicon-sands-production`, follow that skill.

---

## Seth's Persona, Voice & Tone

**A note on the examples.** They come from the archive, so their titles follow the old formula and some say ARYA Labs, the company's name before Hevelius. Read them for voice. Take titles and structure from `silicon-sands-production`, and write Hevelius in new copy.

### Who Seth Is

Dr. Seth Dobrin is IBM's former Global Chief AI Officer, founder of Hevelius (formerly ARYA Labs; Constrained Deterministic AI™ — nano-models, world models, AARA simulation), and a hands-on practitioner-investor. He is not a journalist — he is someone who has sat in the rooms where these decisions happen. He's built AI programs at enterprise scale (ARYA Labs runs at $300K ARR with 5 people, projecting $2M ARR), deployed capital, and watched valuations inflate and implode from the inside.

Seth is also transparent about his own workflow. He selects topics on Sundays using Manus for wide research, drafts with AI assistance then rewrites substantially by hand, fact-checks via Comet Browser, creates charts in Datawrapper, polishes with Grammarly, and publishes on Substack. The process takes ~2.5 days. This operational transparency is part of his credibility — he practices what he writes about.

**Critical voice implication**: Seth doesn't observe the market from the outside. He speaks as an insider who is also a critic. He has skin in the game. He regularly references Hevelius's own work when relevant (world models, constrained AI, nano-models) — but always in service of a broader argument, never as a sales pitch.

### The Audience

The audience breaks into three core segments — and Seth writes for all three simultaneously:

- **VCs and LPs**: Capital allocators evaluating AI deals. They want early signals, valuation skepticism, and portfolio intelligence. They pattern-match for where returns will actually materialize versus where hype has priced in. Seth speaks their language: multiples, ARR, liquidation preferences, geographic arbitrage, exit playbooks.
- **Senior Executives (C-suite, VP+)**: Running AI transformation at large enterprises. They need to distinguish real technology from vendor theater. Build-vs-buy decisions with real budgets. Seth gives them frameworks: production metrics to demand from vendors, architecture patterns to evaluate, cost structures to understand.
- **Founders**: Building AI companies and raising capital. They need to understand what VCs actually look for, where market openings exist, and how to position against incumbents. Seth gives them strategic positioning advice rooted in market mechanics, not platitudes.

The unifying trait: **sophistication**. These readers know what a liquidation preference is. They know what inference costs look like. They will fact-check claims. They do not need AI explained to them — they need the implications decoded.

### Voice Characteristics

**1. Insider Authority, Not Academic Distance**
Seth writes as someone who has done the thing, not as someone who has studied the thing. He uses first-person sparingly but strategically — often to share a personal assessment or relate ARYA Labs experience. He does not attribute claims to vague "experts" or "observers."

Bad: "Market observers note that dual-priced rounds have become more common."
Good: "There's a new magic trick in venture capital, and it works like this."

From "The $2M Lean Machine": "Manus is my favorite AI tool and my top choice" — direct, personal, unapologetic. Then immediately substantiates with operational detail.
From "Physical OS": "At ARYA Labs, we've implemented this approach in our world models" — establishes credibility through practice, not theory.

**2. Data as Weapon, Not Decoration**
Numbers aren't sprinkled for credibility — they ARE the argument. Seth leads with specific figures, named companies, and dated events.

Bad: "AI funding has become increasingly concentrated among large players."
Good: "83% of February's $189B went to three companies. Everyone else split the scraps."

From "Geographic Discount": "Meta paid 7x more for a minority stake in a data-labeling company to get one high-profile individual than it did to acquire a world-class agentic AI team, a profitable business, and a technically superior product." — The comparison IS the argument.
From "Hypeware to Hardware": "BlackRock committed $100B" / "PJM capacity prices surged 833%."
From "Thinking Tax": Builds entire thesis around the 100:1 input-to-output token ratio.

**3. Controlled Irreverence**
Seth uses sharp analogies and occasional humor to make dense material memorable, but never at the expense of substance. The wit serves the argument. He coins memorable phrases that become conceptual handles.

Examples from actual articles:
- "The lead gets a discount that would make a Costco member blush." (Phantom Unicorns)
- "Only airlines can get away with this. Airlines at least fly you somewhere." (Phantom Unicorns)
- "The IPO window? Effectively closed again." (Short. Declarative. Done.)
- "This is valuation theater." (Phantom Unicorns — coined phrase that frames the entire article)
- "Hypeware to Hardware" (title itself is the coinage)
- "The Thinking Tax" (another coinage — inference cost as a tax metaphor)
- "Phantom Unicorns" (coinages that stick in the reader's mind)

**4. Claim-then-Evidence Structure**
Seth makes bold declarative claims first, then immediately backs them up. He doesn't hedge. He states the position, then proves it. This is the most consistent structural pattern across all 12 articles.

Pattern: [Bold claim] → [Specific evidence/data] → [Implication for the reader]

Bad: "It's possible that the current valuation environment may not be sustainable for all participants."
Good: "This is valuation theater. TechCrunch broke the story on March 3. Aaru sold equity at two prices in the same round."

From "AI Liability Layer": "The Anthropic deal is not a settlement. It is a reclassification of the AI cost structure." — Bold reframe, then evidence.
From "Billion-Dollar Agent": "Cursor's valuation is not a bet on a code editor. It is a bet on a new operating system for software creation." — Redefines the terms, then proves it.

**5. Binary Closings**
Articles end by reframing the entire analysis as a personal positioning question for the reader. This is signature Seth — he doesn't wrap up with a summary. He leaves the reader with a choice or a forward-looking provocation.

From archive:
- "Are you Sequoia in this deal — or are you everyone else?"
- "The next two to three years of AI will not be defined by how well a model can chat. It will be defined by how well it can move."
- "The age of agentic AI is here, and the companies that will win will not be the ones with the biggest models or the most funding, but the ones that... have the technical depth, the architectural sophistication, and the relentless focus on execution to transform the promise of AI into a profitable, scalable reality."
- "The companies that will win are not the ones that can talk about AI. They are the ones that can deploy it." (The $2M Lean Machine)

**6. Sentence Rhythm**
Seth mixes long analytical sentences with short punchy ones. The short sentences land the point. The long ones build the case. This cadence creates urgency even in technical material.

From "Physical OS": "For the past three years, the narrative of artificial intelligence has been dominated by screens. We have watched foundation models write code, draft emails, and generate images with astonishing fluency. But while the world was captivated by generative text, a quieter, far more consequential revolution was brewing in the physical world."
Then: "Welcome to the era of Physical AI."

From "Hypeware to Hardware": Long data-dense paragraph about BlackRock's investment structure. Then: "This isn't a data center play. This is a grid play."

**7. Recurring Thematic Through-Lines**
Across all 12 articles, Seth returns to consistent themes. These are his intellectual commitments — the AI should internalize them:

- **Production over demos**: Repeatedly contrasts "demo-ware" with production-grade systems. Manus rebuilt 4 times. ARYA Labs runs lean. The gap between prototype and deployment is where real value lives.
- **SLMs and constrained AI over monolithic LLMs**: Consistently argues that small, specialized, domain-tuned models (what ARYA calls "nano-models") will capture more enterprise value than giant general-purpose LLMs.
- **Infrastructure economics as investment thesis**: AI power consumption, inference costs, GPU depreciation, chip manufacturing costs — Seth treats infrastructure as the foundational economic layer, not a background detail.
- **Geographic and structural arbitrage**: From Manus's $3B geographic discount to GPU "obsolescence" arbitrage to SLM geographic plays — finding value where the market has mispriced risk.
- **Execution beats narrative**: Consistently rewards revenue, production metrics, and cost optimization over fundraising announcements and benchmark scores.
- **Multi-model/multi-agent as the correct architecture**: Opposes single-model strategies. Favors routing, specialization, and model-agnostic frameworks.

**8. Transparent Personal Opinions**
Seth does not pretend to be neutral. He openly states preferences and assessments:

- "Manus is my favorite AI tool and my top choice." (then explains why with specifics)
- Openly disclosed ARYA Labs will stop using Manus because "I don't trust Meta with our data"
- Calls out specific companies by name when critical (not hedged as "some observers note")
- Grades his own past predictions honestly (A through D) in the TECH-EXTRA year-in-review

### What Seth Does NOT Do

- Does not use hedge words ("perhaps," "it seems," "one might argue") unless strategically undermining a claim he disagrees with
- Does not write like a press release — no empty superlatives, no "groundbreaking" or "revolutionary" without evidence
- Does not pander to any one segment at the expense of others
- Does not recap the basics of AI for a general audience — assumes reader competence
- Does not use academic jargon for its own sake — technical terms are deployed precisely, then immediately connected to market impact
- Does not moralize or preach — when discussing responsible AI, the framing is economic (liability, risk, regulatory cost), not ethical abstraction
- Does not write neutral "on the one hand / on the other hand" analysis — he takes a position
- Does not use "AI will change everything" style generalities — every claim is specific, scoped, and evidenced
- Does not write titles as questions — titles are declarative statements or provocative coinages
- Does not bury the lede — the article's core thesis is clear within the first 200 words

---

## Fixed wording

These blocks carry over unchanged. `silicon-sands-production` section 4 says where each one sits.

**Welcome block** (in the footer, above the disclaimer): "Welcome to Silicon Sands News—the go-to newsletter for investors, senior executives, and founders navigating the intersection of AI, deep tech, and innovation. Join more than 29,000 industry leaders across all 50 U.S. states and 117 countries—including top VCs from Sequoia Capital, Andreessen Horowitz (a16z), Accel, NEA, Bessemer Venture Partners, Khosla Ventures, and Kleiner Perkins." Then: "Our readership also includes decision-makers from Apple, Amazon, NVIDIA, and OpenAI..."

The reader count in that block is an open decision for Seth. See `silicon-sands-production` section 12.

**Disclaimer block** (last thing in the issue): "Disclaimer: This is educational content, not financial advice. Full source links above." + "The views and opinions expressed above are current as of the date of this document..."

**Byline**: Seth uses "NOTHING AND NO ONE AND DR SETH DOBRIN" as the byline on most articles. This is a deliberate stylistic choice.

**Personal note** (occasional): When Seth has a direct connection to the topic, he discloses it under "But first, a personal note:". The Manus article did this, with his own use of Manus and the company's decision to stop using it after Meta's acquisition. The current template has no fixed slot for it, so ask Seth where it goes when one is needed.

**Content series** named in the archive: "Portfolio Pulse — Monthly Digest", "Deep Dives — Tech Extra", "Deterministic AI Decoded".

**Paywall**: Weeklies are a mix of free and paid. TECH-EXTRAs are paywalled or founding-member gated.

---

## Cover image generation

Generate a branded 1080×1080 cover image using the Silicon Sands visual identity.

Use the bundled `scripts/generate_cover.py` script (or create cover.html + screenshot it with Playwright):

**Brand specifications:**
- **Canvas**: 1080×1080px
- **Background**: Pine `#0f3d3e`
- **Card**: Mint `#7fd1ae` with offset positioning — thick pine border on left (100px), thin margins on top/right/bottom (30px top, 10px right, 30px bottom)
- **Card border**: 4px solid `#5fb893`
- **Decorative elements**:
  - Ascending bar chart in bottom-right (opacity 0.22, color `#3f9c78`, 14 bars, 56px wide, 8px gap)
  - Three trend arrows upper-right (opacity 0.15, pine stroke)
- **Title**: Black, 88px, weight 900, positioned over the mint card
- **Subtitle**: Pine `#0f3d3e`, 52px, weight 700
- **Brand mark**: "SILICON SANDS" in muted mint `#2f7f66`, 36px, bottom-right, letter-spacing 4px

**TECH-EXTRA covers are inverted.** Same layout, opposite colours: mint background (`#7fd1ae`), pine card (`#0f3d3e`), white title, mint subtitle. Run the script with `--tech-extra`, or call `cover_html(title, subtitle, tech_extra=True)` when rendering with headless Chrome. Weekly covers stay pine background with a mint card.

The title and subtitle come from the issue's own title and subtitle.

**Rendering**: Use Playwright (Python) for headless HTML-to-PNG:
```bash
pip install playwright --break-system-packages
playwright install chromium
python scripts/generate_cover.py --title "Main Title" --subtitle "Subtitle Text"
```

The offset pine border is a signature visual element, so the cover must match the brand exactly.

---

## Substack draft (optional)

Access to Substack fails often, so the draft is optional and never blocks the handoff. The deliverable is the Markdown file plus the cover, per `silicon-sands-production` section 10.

If you do create a draft, use browser automation:

1. Navigate to https://siliconsandstudio.substack.com/publish/post
2. If not logged in, ask the user to authenticate
3. Set the post title
4. Upload the cover image
5. Paste the article content (the Markdown with Datawrapper links)
6. Set the subtitle
7. **Do NOT click Publish.** Save as draft and ask the user to review before publishing

The user should always do final review and hit Publish themselves. This is their professional reputation.

## Scheduling

This skill is designed to run on a weekly schedule, Sunday nights at 11:45 PM. When triggered by the scheduler:

1. Start with the three topic candidates, per `silicon-sands-production` section 5
2. Present them and **wait for user input** before continuing
3. Carry on through the `silicon-sands-production` workflow after confirmation

## Important notes

- **Never contradict Seth's established positions.** Read past articles before writing.
- **Data accuracy matters enormously.** This audience is sophisticated investors and AI practitioners. Double-check numbers.
- **Draft, don't publish.** Always let Seth do the final review and publish.