# Research: B2B Technical Content-Opportunity Rubric

Grounded in five research angles run in parallel via a custom Workflow script
(5 agents, within the 10-agent cap). Feeds `skills/identify_opportunities.md`
(Task 6).

## 1. What makes a strong B2B technical content hook

### Specificity beats generality

The single most consistent finding across sources: a hook that names a number, a
timeframe, or a named failure outperforms a hook that names a category or a
value adjective ("innovative," "seamless," "powerful").

- **Koka Sexton** (ex-LinkedIn/Slack, B2B demand-gen) frames specificity as
  "the cheat code": "How to grow your pipeline" underperforms "How we grew
  pipeline 40% in 90 days" by "roughly 3–5x on click rate" in his review of
  B2B posts, and he found the majority of failed posts "started with the
  topic instead of the specific insight." — [The Four Content Hooks That
  Actually Convert](https://kokasexton.com/content-hooks-that-convert-b2b/)
- **Content Marketing Institute** (Dennis Shiao, 2024) cites Motion's headline
  "There are now 13 months in a year" beating generic productivity copy —
  precision plus the unexpected creates the pull. — [How To Catch Audiences
  With Extraordinary Hooks](https://contentmarketinginstitute.com/audience-building/how-to-catch-audiences-with-extraordinary-hooks)
- **The Simons Group** frames specificity as a *filter*, not a lure: it
  narrows the audience, lowering total clicks but raising lead quality,
  because B2B buyers read to solve a problem tied to a measurable goal. —
  [Hook Them In: How to Create Powerful B2B Headlines](https://thesimonsgroup.com/hook-them-in-how-to-create-powerful-b2b-headlines/)
- **Ross Simmonds** (Foundation Marketing) calls this writing to the "problem
  core" instead of the "semantic core": pull exact language from support
  tickets/complaints rather than keyword tools, producing "Why You're
  Overpaying 30% for Cloud and How to Stop It Today" instead of "What is
  Cloud Services." — [Foundation Marketing / Ross Simmonds](https://foundationinc.co/team/ross-simmonds/)
- **April Dunford** (*Obviously Awesome*) makes the same case at the
  positioning layer: "we sell to small businesses" isn't specific enough to
  make a product's value obvious — positioning must narrow before messaging
  can work at all. — [aprildunford.com/books](https://www.aprildunford.com/books)
- **Open Strategy Partners** (developer-relations agency) notes technical
  readers "value substance over style, accuracy over hype," and specific
  scenarios are "far more compelling than vague or general claims" because
  engineers are trained to distrust anything that sounds like it applies to
  everyone equally. — [OSP: Best practices in marketing to software
  developers](https://openstrategypartners.com/blog/how-to-choose-the-right-developer-marketing-agency-for-your-business/)

### Contrarian / counterintuitive framing

- **Elisa Gabbert (WordStream)**: contrarian content works because "when you
  say something counter to received wisdom, people pay attention" — a
  pattern interrupt; "controversial ideas have a huge ripple effect because
  people take an interest... whether or not they agree." — [Contrarian
  Content Marketing](https://www.wordstream.com/blog/ws/2014/05/19/contrarian-content-marketing)
- The load-bearing caveat, stated near-identically in two independent
  sources: the contrarian claim **must be defensible, not just provocative**.
  WordStream: "you have to actually believe what you're saying... don't
  invent contrary opinions just to get attention," backed by real/internal
  data. Sexton, independently: "the best contrarian hooks attack a partial
  truth, not a complete falsehood."
- **Andy Raskin**'s strategic-narrative framework for B2B sales is the
  enterprise-scale version: instead of "we're better than competitor X," the
  strongest B2B narratives assert the world itself has changed (Salesforce's
  "end of software"). Raskin: "the most powerful narratives are always
  'wrong,' in that they've sacrificed completeness for brevity" — the
  provocative simplification is the point, not a hedge. — [Andy Raskin on
  strategic narrative](https://dylan.tweney.com/the-art-of-strategic-narrative-a-conversation-with-andy-raskin-2/)
- For a technical audience, the "defensible, not just provocative" caveat is
  non-negotiable: a contrarian claim that doesn't survive an engineer's
  five-minute fact-check destroys trust faster than a bland claim would.

### Concrete failure story beats abstract claim

This is the best-evidenced of the three mechanisms.

- **Chip and Dan Heath's *Made to Stick*** names "Concrete" as one of six
  properties (SUCCESS: Simple, Unexpected, Concrete, Credible, Emotional,
  Stories). Their diagnostic: "A V-8 engine is concrete; 'high-performance'
  is abstract." They also note technical experts drift toward abstraction
  because deep subject knowledge makes people compress detail into patterns —
  the opposite of what makes an idea stick for someone earlier in the
  learning curve. — [Made to Stick summary](https://readingraphics.com/book-summary-made-to-stick/),
  [Heath Brothers](https://heathbrothers.com/made-to-stick-introduction/)
- **The Stanford classroom study** cited in *Made to Stick*: students gave
  one-minute persuasive speeches on crime statistics; "speakers averaged 2.5
  statistics per talk and only 1 in 10 told a story" — but a week later,
  "63% of listeners remembered the stories, and only 5% could recall a
  single statistic." Cited via [Forbes Councils: The Power Of Storytelling
  In High-Tech B2B](https://www.forbes.com/councils/forbescommunicationscouncil/2025/11/04/the-power-of-storytelling-in-high-tech-b2b-how-to-turn-complexity-into-connection/)
  (Cheryl Ragland, CMO Spirent) and corroborated independently in secondary
  summaries of the Heath research — note this is a widely-reproduced
  secondary citation, not a primary study fetch.
- **Narrative transportation theory** (Green & Brock, 2000) provides
  peer-reviewed grounding: persuasion through story works via
  "transportation" — emotional engagement, identification with the
  protagonist, and perceived authenticity drive belief change more reliably
  than argument alone. The literature is mixed on story-vs-statistics in
  domains needing precise risk calibration, but consistent that narrative
  outperforms bare argument for belief change and recall. — [Narrative
  transportation: a systematic literature review, Psychology & Marketing
  (2024)](https://onlinelibrary.wiley.com/doi/full/10.1002/mar.22011),
  [Transportation theory, Wikipedia overview](https://en.wikipedia.org/wiki/Transportation_theory_(psychology))
- **Developer-marketing-specific evidence** (strongest, most directly
  applicable strand):
  - **Justin Duke (Buttondown)**: Stripe's engineering post on migrating
    hundreds of millions of subscription objects was still cited as a
    favorite technical blog post "five years" after publication, because "a
    guide to migration is one thing. A guide written from the trenches after
    migrating one of the largest online services? That's another thing
    entirely." His framing for developer content generally: tell people what
    you'll build, what you built and why, what happened afterward — the
    failure/complication is what earns attention, not the plan. — [Developer
    marketing is show and tell](https://buttondown.com/blog/developer-marketing-is-show-and-tell)
  - **Jakub Czakon** (CMO who scaled an ML dev-tool startup to Series A):
    replace "innovative AI-driven email automation" with "email client that
    sends automatic responses based on your history"; names "I can build
    this myself" as the honest competitor to acknowledge, because developers
    "do not want to be persuaded," they want to be shown. — [Developer
    marketing guide](https://www.markepear.dev/blog/developer-marketing-guide)
  - **Public postmortems** — GitLab's 2017 300GB data-deletion incident,
    Cloudflare, Vercel — are repeatedly cited as outperforming marketing copy
    for trust-building with technical buyers: "radical transparency when
    things break builds the kind of trust that no landing page ever will,"
    because a described failure with a named root cause is falsifiable in a
    way a reliability claim is not. — [Public Postmortems are Underrated
    Marketing](https://www.openstatus.dev/guides/public-postmortem-underrated-marketing)

### Caveat from adversarial verification

One source (`letshighlight.com`, claiming a specific "43% increase in
credibility from specific data") could not be verified — it is vendor blog
content with no cited methodology, and its own use of a suspiciously precise,
unsourced percentage is an irony given the topic. That figure should not be
cited; its general claim (specificity > vagueness) is redundant with the
better-sourced findings above.

### Applied checklist

1. **Replace the category with the number or the name** (Sexton, CMI,
   Simmonds, Dunford).
2. **If taking a contrarian stance, name the partial truth being attacked and
   cite the evidence behind it in the same breath** (Gabbert/WordStream,
   Sexton, Raskin).
3. **Open with the failure, not the feature** — a postmortem-style incident
   or a builder's-account structure consistently outperforms a capability
   claim (Heath/Made to Stick, Duke/Buttondown, Czakon, OpenStatus,
   Forbes/Ragland).
4. **Reserve the abstract claim for the second paragraph, never the first** —
   abstraction should explain *why* the concrete failure generalizes, after
   the specific instance, matching how both Made to Stick's "Concrete"
   principle and the Stanford story-vs-statistic study show recall and
   belief change favor sequence-from-specific over sequence-from-general.

## 2. How editorial teams evaluate pitched ideas

### Rubric-based pitch evaluation frameworks

**Newsroom side:**

- **Poynter, "3 Guidelines for a Good Story Pitch"** (Vicki Krueger, 2016):
  the classic three-part rubric — (1) *The Idea*, a specific statement of the
  story with conflict/tension/newsworthiness stated plainly, not just a
  topic; (2) *A Reporting Plan*, evidence of preliminary work (identified
  interview subjects, sound/scene possibilities); (3) *A Time Peg* — the
  pitch must answer "So what? Why do this story now? Why should the audience
  care?" Krueger: pitches need to "prod, pique and provoke" enough to make it
  "impossible for an editor or producer to say no." — [3 Guidelines for a
  Good Story Pitch](https://www.poynter.org/educators-students/2016/3-guidelines-for-a-good-story-pitch/)
- **NBCU Academy**, quoting **Matt Glassman** (VP Regional Editorial, NBC
  News, 25+ years): the fundamental question every pitch must answer is "Why
  this story, and why am I doing it?" His rubric: identified characters
  strong enough to carry the story, concrete visuals, credibility elements
  (stats/research/expert validation), explicit audience relevance ("what
  will the target audience find valuable," not what interests the pitcher),
  and practical logistics. A winning pitch prompts "Oh, I didn't know that"
  or "Wow, that's interesting." — [How to Write a Pitch](https://nbcuacademy.com/how-to-write-a-pitch/)

**Content-marketing side:**

- **Content Marketing Institute** (Lindy Roux, VP/Managing Director, Tendo
  Communications) describes a two-track rubric run quarterly on batches of
  "100–200 assets": *Quantitative* (1–5 scale against benchmarks — exposure,
  engagement, conversion, redistribution) and *Qualitative* (yes/no,
  averaged — brand-voice consistency, clarity & accuracy, discoverability,
  engagement-technique fit, relevance, authenticity/non-AI-generated). Roux:
  "Have the same person review all the content to avoid any variance in
  qualitative scoring standards." Low-low scores get pulled; high-high gets
  replicated. — [How to Set Up a Content Scoring Process for Better
  Decisions](https://contentmarketinginstitute.com/analytics-data/how-to-set-up-a-content-scoring-process-for-better-decisions)
- **Ten Speed** (Kevin King) gives a 5-dimension, 4-point rubric applied
  pre-publish — Focus & Clarity, Evidence & Support, Organization & Flow,
  Engagement & Readability, Mechanics & Polish (4 = exceeds, 3 = meets, 2 =
  developing, 1 = needs significant work, averaged), plus five qualitative
  non-negotiables. Will Yang (Instrumentl): "Good content is always focused
  on providing value to the audience." Laia Quintana (TeamUp): "Good content
  includes depth of research, factual accuracy, and a clear, logical
  structure." — [Good Content Defined](https://www.tenspeed.io/blog/good-content-meaning)
- **Contently** operationalizes pitch intake for brand newsrooms with a
  "pitch request" feature and an "SEO Story Ideas" tool that screens concepts
  for search viability against existing content strategy before a full brief
  is written — the content-marketing analog of an editor triaging a slate of
  pitches. — [Content Strategy 101 / product pages](https://contently.com/2011/05/23/content-strategy-101-how-to-create-an-editorial-calendar-for-your-blog/)

### Headline-quality tests

- **Upworthy's "25 headlines" rule** (Adam Mordecai, Editor-at-Large): every
  piece required 25 candidate headlines before publishing, then a subset was
  A/B tested live and the highest-clicking version promoted. Mordecai: "The
  reason it's always 25, no less, is that it forces you to think waaaay
  outside the box... You get desperate around headline 21, and do something
  so out of left field that it's not the typical headline" — a practice
  inherited from The Onion, where they'd "crap out 25 headlines" as fast as
  possible. — [Upworthy's Adam Mordecai Explains Why 25 Headlines Per
  Article](https://www.ucreative.com/behavioral-science/upworthys-adam-mordecai-explains-why-25-headlines-per-article/)
  Upworthy's 2013–2015 A/B-test dataset — reported as "105,000+ headlines
  across 22,700+ stories, 5.7M clicks from 370M impressions" — was later
  released to researchers and is widely cited as the largest natural
  experiment on headline performance (via Nieman Lab and secondary academic
  coverage).
- **Clarity-over-cleverness / curiosity-gap tension**: practitioner guidance
  (Copyblogger, Adobe) converges on the rule that a headline must communicate
  reader value *before* the click — vague, pure curiosity-gap headlines
  underperform explicit, concrete ones once audiences learn to distrust
  them. A 2024 *Scientific Reports* meta-analysis ("When curiosity gaps
  backfire: effects of headline concreteness on information selection
  decisions") backs this: the payoff from concreteness vs. curiosity-gap
  framing depends on the concreteness of the surrounding headline set — no
  universal winner, but pure information-withholding is the riskiest
  long-term strategy. — [nature.com/articles/s41598-024-81575-9](https://www.nature.com/articles/s41598-024-81575-9)
- **CoSchedule's Headline Analyzer / Headline Studio** operationalizes
  headline quality as a scored checklist: word-type balance ("common
  ~20–30%, uncommon 10–20%, emotional 10–15%, power words"), sentiment
  polarity, word/character count, reading-grade level, clarity, and
  skimmability — a headline "so what" test reduced to a repeatable score. —
  [coschedule.com/headline-analyzer](https://coschedule.com/headline-analyzer),
  [coschedule.com/headline-studio](https://coschedule.com/headline-studio)
- **BuzzFeed's Editorial Standards and Ethics Guide** treats headline
  *accuracy* (not cleverness) as the governance question: display copy can
  be updated for clarity/style without a formal correction, but a factual
  error in a headline requires one — the editorial-standards layer cares
  whether the headline is true; the craft layer above is where clickability
  gets adjudicated. — [BuzzFeed Editorial Standards And Ethics
  Guide](https://www.buzzfeed.com/buzzfeedstaff/buzzfeed-standards-ethics-guide)

### "So what" / "why now" / relevance tests

- **Poynter's time-peg test** (above) is the clearest formal statement: "So
  what? Why do this story now? Why should the audience care?"
- **BuzzStream**, "Why You Need to Use 'Why Now?' For Your Journalist
  Pitches" collects converging practitioner testimony: **Rob Waugh**
  (freelance journalist) — pitches "have to be timely... increases the
  chance they'll read further"; **Joni Sweet** (freelance journalist) —
  tying a story "to a timely trend, new research, or a current conversation
  immediately makes the story more compelling"; **Mike Fahey** (former
  15-year news producer) — a strong pitch must "explain why the story
  matters right now... gives editors confidence that coverage will feel
  timely instead of promotional." Recommends "why now" appear in the subject
  line and first/second sentence. — [buzzstream.com/blog/why-now](https://www.buzzstream.com/blog/why-now/)
- **Classical news-values framework** underlies most "so what" tests even
  when unnamed: timeliness, proximity, impact, prominence, the unusual
  ("if a dog bites a man, that's not news... if a man bites a dog, that is
  news"), conflict, human interest. — [7 Key Criteria for
  Newsworthiness](https://journalism.university/media-information-literacy/what-makes-news-key-criteria-newsworthiness/).
  Academic root: **Galtung and Ruge's 1965 study** formalized twelve news
  factors (frequency, timeliness, proximity, negativity, conflict,
  prominence, unexpectedness, meaningfulness, eliteness), later updated by
  **Harcup and O'Neill (2001, 2016)** to add shareability and digital
  immediacy. — via [Wikipedia, "News values"](https://en.wikipedia.org/wiki/News_values)
- **BBC Editorial Guidelines** encode this as "due weight" and "public
  interest": "News in whatever form must be treated with due impartiality,
  giving due weight to events, opinion and main strands of argument," and
  potential harm/offense "must be weighed against the public interest" — a
  proportionality test rather than a pitch-stage checklist. (Accessed via
  search excerpt; direct fetch of bbc.co.uk/editorialguidelines was
  blocked.)
- **HubSpot's editing checklist** asks the same relevance question for a
  blog/SEO context: "Does this topic align with our content strategy? Will
  our readers/buyer personas care about it? Have we covered this topic
  comprehensively in the past? Will it add anything new and interesting
  amongst all the content clutter on the web?" If already covered, it
  recommends updating the old post rather than publishing new. — [The
  Ultimate Online Editing and Proofreading
  Checklist](https://blog.hubspot.com/marketing/ultimate-editing-checklist)

### Practical pre-greenlight checklist (synthesized)

| Test | Newsroom phrasing | Content-marketing phrasing |
|---|---|---|
| Core premise | "A specific statement about the story you wish to tell" (Poynter) | "Central purpose immediately clear" (Ten Speed) |
| Why this, why me | "Why this story, and why am I doing it?" (Glassman/NBCU) | Does it align with our content strategy? (HubSpot) |
| Timeliness | "So what? Why do this story now?" (Poynter); "why now" in subject line (BuzzStream) | Is this topic relevant/timely? (HubSpot) |
| Audience payoff | What the audience finds valuable, not the pitcher (Glassman) | "Will our readers/buyer personas care about it?" (HubSpot) |
| Non-redundancy | Fresh angle vs. what's already covered | Update/republish instead of duplicating (HubSpot) |
| Evidence of feasibility | Reporting plan: sources, visuals, credibility data (Poynter; Glassman) | Claims backed by specific data/named sources (Ten Speed) |
| Proportionality/ethics | "Due weight," public interest vs. harm (BBC) | Authenticity and brand-voice checks (CMI/Roux) |
| Headline gate | Accuracy governs corrections, separate from clickability (BuzzFeed) | Word-balance/sentiment/clarity score (CoSchedule); 25-headline volume test (Upworthy) |

Contributor-facing checklists restate the same tests outward: Fast Company's
contributor guidelines don't accept cold pitches/outlines at all — they want
a finished 600–900 word draft from an identifiable industry leader, which
front-loads the credibility and unique-angle tests onto the contributor. —
[Fast Company submission guidelines](https://www.fastcompany.com/3008467/guidelines-submitting-contributed-articles-fast-company-and-tips-getting-published)

### Discarded claim

An initial search summary attributed a "three-grade newsworthy / partially
newsworthy / not newsworthy" system to the Reuters Handbook of Journalism. A
direct fetch of the primary handbook PDF could not confirm this passage, and
no second independent source corroborated it — it is omitted here rather than
reported as verified fact.

## 3. Named rubric criteria: specificity, timeliness, provability

**Headline finding:** no single canonical, widely-adopted framework packages
all three dimensions together under those exact labels as a scoring rubric
for content ideas. Each has its own independently-named lineage:

| Dimension | Strongest named lineage | Field of origin |
|---|---|---|
| Timeliness | News-values theory (Galtung & Ruge; Harcup & O'Neill) | Journalism/mass-communication research |
| Specificity | The Five Ws (and H); "unambiguity" in news-values theory | Journalism craft convention |
| Provability | CRAAP Test; SPJ Code of Ethics; "discipline of verification" (Kovach & Rosenstiel); IFCN Code of Principles; E-E-A-T | Library science, journalism ethics, fact-checking, SEO |

### Timeliness

- **Galtung & Ruge, "The Structure of Foreign News,"** *Journal of Peace
  Research* 2(1), 1965 — the founding text of news-values theory. Of their 12
  factors, **"Frequency"** is the timeliness criterion (events whose
  duration matches the news cycle's publication rhythm get selected over
  slow-building ones); they also named **"Threshold"** (scale/intensity
  needed to clear the bar) and **"Unambiguity"** (see Specificity below). —
  [primary PDF](https://eprints.hud.ac.uk/id/eprint/27381/1/What%20is%20news%20Original.pdf);
  secondary summary: [Purdue OWL](https://owl.purdue.edu/owl/subject_specific_writing/journalism_and_journalistic_writing/components_of_newsworthiness.html)
- **Harcup & O'Neill, "What Is News? News Values Revisited (Again),"**
  *Journalism Studies* 18(12), 2017 — their revised 15-value list doesn't use
  "timeliness" as a standalone item (treated as a precondition of news at
  all) but operationalizes currency via **"Follow-up"** (stories already in
  the news) and **"Shareability"** (real-time social amplification). Full
  verified list: Exclusivity, Bad news, Conflict, Surprise, Audio-visuals,
  Shareability, Entertainment, Drama, Follow-up, Power elite, Relevance,
  Magnitude, Celebrity, Good news, News organisation's agenda. —
  [tandfonline.com](https://www.tandfonline.com/doi/abs/10.1080/1461670X.2016.1150193);
  secondary confirmation: [owenspencer-thomas.com](https://owenspencer-thomas.com/journalism/newsvalues/harcup-and-oneill-2016/)
- **PR/media-writing "eight news values"** tradition (commonly attributed to
  Dennis Wilcox et al.) lists Timeliness alongside impact, prominence,
  proximity, conflict, human interest, and the unusual — attribution against
  a primary edition could not be independently confirmed; multiple secondary
  PR/journalism-course sources converge on the list but the attribution isn't
  airtight. — [newsworthyllc.com](https://newsworthyllc.com/2022/08/04/news-values-8-criteria-that-will-actually-get-you-news-coverage/),
  [digitalthirdcoast.com](https://www.digitalthirdcoast.com/blog/values-content-newsworthy)
- **CRAAP Test** — "Currency: the timeliness of the information" (full entry
  under Provability below).
- **"Ten Simple Rules for Writing Scientific Op-Ed Articles"** (Goh & Bourne,
  *PLOS Computational Biology* 16(9), 2020) — Rule 1 is literally "Be timely
  or timeless." — [pmc.ncbi.nlm.nih.gov/articles/PMC7498099](https://pmc.ncbi.nlm.nih.gov/articles/PMC7498099/)

### Specificity

- **The Five Ws (and H)** — Who, What, When, Where, Why (+ How); a
  journalism-education standard in classroom use since 1917; requires a
  story to name concrete particulars before it's considered complete — the
  most direct historical antecedent of "specificity" as a scoring criterion.
  — [Wikipedia: Five Ws](https://en.wikipedia.org/wiki/Five_Ws), [IJNet: Digging Deeper](https://ijnet.org/en/story/digging-deeper-5-ws-journalism)
- **Galtung & Ruge's "Unambiguity"** (1965) — "the less ambiguity [in how an
  event can be interpreted], the more likely it is to become news" —
  specificity framed as a selection filter rather than a writing checklist.
- **Op-ed/pitch craft guides** repeatedly encode specificity as a named
  gate: editors reject pitches as "a topic, not a story," and guides
  (Harvard Kennedy School's Seglin guide, The OpEd Project) insist a piece
  argue one specific, falsifiable claim rather than a broad theme. —
  [HKS Seglin guide (PDF)](https://projects.iq.harvard.edu/files/hks-communications-program/files/new_seglin_how_to_write_an_oped_1_25_17_7.pdf),
  [The OpEd Project resources](https://www.theopedproject.org/resources)
- **CMI's scoring rubric** (Lindy Roux) bundles specificity-adjacent
  judgment under "Authenticity" (originality, non-derivative) and "Clarity
  and Accuracy."

### Provability

- **CRAAP Test** — created by **Sarah Blakeslee**, Meriam Library, CSU
  Chico; first published in *LOEX Quarterly* 31(3), 2004. Confirmed directly
  from the library's primary handout (CC BY 4.0): Currency (timeliness),
  Relevance, Authority, **Accuracy** — "the reliability, truthfulness and
  correctness of the content"; "Is the information supported by evidence?
  ... Can you verify any of the information in another source?" (this is the
  provability criterion, named explicitly), and Purpose. — [primary PDF](https://library.csuchico.edu/sites/default/files/craap-test.pdf),
  [Wikipedia overview](https://en.wikipedia.org/wiki/CRAAP_test)
- **SPJ Code of Ethics**, "Seek Truth and Report It" pillar: "Verify
  information before releasing it"; "Use original sources whenever
  possible." Provability as a professional-ethics obligation. —
  [spj.org/spj-code-of-ethics](https://www.spj.org/spj-code-of-ethics/)
- **Kovach & Rosenstiel, *The Elements of Journalism*** — central claim: "the
  essence of journalism is a discipline of verification," built on
  transparency, humility, and originality; distinguishes journalism from
  propaganda/advertising on provability grounds. — [tomrosenstiel.com](https://www.tomrosenstiel.com/essential/journalism-as-a-discipline-of-verification/)
- **IFCN (International Fact-Checking Network) Code of Principles**
  (Poynter) — signatories commit to "transparency of sources," providing
  "all sources in enough detail that readers can replicate their work" — an
  explicit, auditable provability standard used to certify fact-checking
  organizations (31 assessed criteria). — [ifcncodeofprinciples.poynter.org](https://ifcncodeofprinciples.poynter.org/),
  [accountablejournalism.org](https://accountablejournalism.org/ethics-codes/international-fact-checking-network-fact-checkers-code-of-principles)
- **Google Search Quality Rater Guidelines — E-E-A-T** (Experience,
  Expertise, Authoritativeness, Trustworthiness). Trust is described by
  Google as "the most important" of the four components — a
  provability proxy at scale, even though it doesn't score individual
  claims. — [Google, E-E-A-T raters guidelines](https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t),
  [Quality Rater Guidelines (PDF)](https://services.google.com/fh/files/misc/hsw-sqrg.pdf)

### Closest single rubric bundling all three (lower-authority, flagged)

"AI Content Quality Rubric: 12-Point Scoring System" (digitalapplied.com, an
agency blog, not an institutional standard) is the one artifact found that
names all three dimensions inside one content-idea/content-output scorecard:
Factual Freshness (0–10, "data current within relevant timeframe") →
timeliness; Factual Accuracy + Source Attribution + Citation Density +
Citation-Worthiness (0–10 each) → provability; Original Analysis/Opinion
Strength (0–10) → loosely maps to specificity. Treat as one practitioner's
synthesis, not a peer-reviewed or industry-standard framework. — [digitalapplied.com/blog/ai-content-quality-rubric-12-point-scoring-system](https://www.digitalapplied.com/blog/ai-content-quality-rubric-12-point-scoring-system)

### Adjacent frameworks that do NOT match (for contrast)

These are commonly cited "idea scoring" systems in content/growth marketing,
but they score **prioritization** (effort vs. impact), not truth-value
dimensions, and shouldn't be conflated with the specificity/timeliness/
provability triad: **ICE** (Impact, Confidence, Ease — Sean Ellis growth
hacking), **RICE** (Reach, Impact, Confidence, Effort — Intercom), **LICE**
(Lead quality, Impact, Cost, Effort — Josh Pigford/Baremetrics, built on
Weinberg & Mares' *Traction*). — [baremetrics.com/blog/marketing-idea-scoring-system](https://baremetrics.com/blog/marketing-idea-scoring-system)

### Bottom line for sourcing a rubric

Cite **Galtung & Ruge (1965)** and **Harcup & O'Neill (2017)** for
timeliness/newsworthiness legitimacy; cite the **Five Ws** convention for
specificity; cite the **CRAAP Test's "Accuracy" criterion** and/or **SPJ's
"verify before releasing"** standard for provability — the two most
rigorously sourced, primary-document-confirmed frameworks found in this
research.

## 4. Matching content angle to format (DevRel practice)

No single canonical "three-way decision tree" (explainer vs. sales brief vs.
video) exists as a published artifact — the field converges on it from
several adjacent, overlapping frameworks.

### Heuristic 1: map format to funnel stage / developer journey stage

- **Adam DuVander** (independent DevRel consultant, everydeveloper.com):
  TOFU (broad awareness; risk is "the curse of the generic" — content so
  broad it attracts nobody qualified); MOFU (his recommended focus —
  "focus on problems before your product… developer problems unlock
  developer benefits, which can lead to interest"; hardest to produce, where
  use-case tutorials live); BOFU (product-focused, "the most obvious in your
  content calendar," but warns teams wrongly expect it to attract new
  visitors — "that's not its job"; closest match to a sales-oriented asset:
  it closes, doesn't discover). — [The Marketing Funnel for Technical
  Products](https://everydeveloper.com/marketing-funnel-for-technical-products/)
- **Martin Gontovnikas ("Gonto")** (ex-CMO Vercel, scaled Auth0 0-to-
  acquisition, now GP Hypergrowth Partners) with **Matteo Tittarelli** — the
  clearest match to a three-way split: *Exploration* (docs, quick-start
  guides, plain-English differentiation — "no frills"); *Demo* (working
  samples, architecture diagrams, step-by-step deployment guides — a
  hands-on artifact, not prose); *Internal Sale* — explicitly named
  "convince your boss" content packs (slide decks, one-pagers, use-case
  landing pages, templates for sharing with a non-technical manager). This
  is their name for the "short sales brief" format, deliberately placed
  *after* self-serve technical exploration — an artifact for the developer
  to hand upward, not one aimed at converting the developer. — [The
  Developer Marketing Funnel](https://playbooks.hypergrowthpartners.com/p/the-developer-marketing-funnel)
- **Thalia Barrera** (Parallel Content) layers similarly: documentation as
  foundation → blog posts for "why developers should care, how it fits into
  real architectures" at consideration → concept explainers/tutorials for
  top-of-funnel discovery (also what AI-assistant citations favor most). —
  [The DevRel Content Stack](https://parallelcontent.ai/blog/devrel-content-stack)

### Heuristic 2 (orthogonal): match format to task type, independent of funnel stage

- **Prashant Sridharan** (30 years in developer marketing — Sun, Microsoft,
  AWS, Meta, Twitter, Supabase; author of *Picks and Shovels*): code-heavy,
  copy-paste-and-follow-along topics are "best-served through the written
  word (or a combination)" — video is a poor fit when the reader needs to
  work alongside you at their own pace. Recommends instrumenting and
  measuring, then "cycle off one form of content and onto another" based on
  data rather than a priori rules. — [The 12 Types of Content That Work for
  Developers](https://www.strategicnerds.com/blog/the-12-types-of-content-that-work-for-developers)
- **Draft.dev** (developer-content production agency): tutorials/guides →
  awareness and trust; comparisons and **persuasive writing** (aimed at
  technical decision-makers, requiring "a mix of engineering experience and
  domain expertise") → consideration/decision, and explicitly still
  *written*, not video, for a technical evaluator weighing options. Video is
  reserved for practical, visual, sequential demonstration (product demos,
  feature explainers) and explicitly not for "marketing fluff" — "nobody's
  watching our videos for entertainment value. They're trying to get the
  information they need." — [draft.dev/content-types](https://draft.dev/content-types),
  [How to Create Effective Video Content for Developers](https://draft.dev/learn/how-to-create-effective-video-content-for-developers)
- **Kevin Lewis** (Director of DevRel, Directus; formerly Apify): video's
  comparative advantage is concentrated at the awareness stage specifically
  because of storytelling and distribution portability ("one asset natively
  published across platforms"), citing HubSpot data that short-form video
  has the highest content ROI — this HubSpot stat is cited secondhand by
  Lewis and should be treated as unverified beyond that single reporting
  chain. He does not claim video generalizes to technical depth or sales use
  cases — narrowly about top-of-funnel reach, cross-checking against
  Draft.dev's "video ≠ persuasion/reference" position. — [Building a video
  production strategy](https://developerrelations.com/talks/building-a-video-production-strategy/)

### Sales-brief-specific guidance: a different genre, not just a shorter explainer

- **Dock.us** (sales-enablement platform), citing **Ben Solari** (VP Sales,
  Jellyfish): the dividing line isn't length, it's audience-facing job.
  Educational/technical content teaches *how* a thing works; sales-enablement
  content for technical buyers teaches *why to buy* — it has to arm the
  technical champion with an economic argument to make internally ("here's
  how you talk to your CFO around R&D spend"). This is the same shape as
  Gonto/Tittarelli's "internal sale" stage — two independent sources
  converge: a sales-facing asset exists to help a developer/champion sell
  upward, not to educate them. — [How to sell to technical buyers,
  developers, and engineers](https://www.dock.us/library/technical-buyers)

### Real-company practice (lighter corroboration — single-source each)

- **Twilio**, reported via **Matt Makai** (Director, Developer Content at
  Twilio, ex-Twilio Developer Evangelist): Twilio's Builder Content team
  ("5,000+ posts") runs "roughly 20–30% brand-awareness content (general
  topics like 'What is GPT-3?')" against "70% close-to-business content" (a
  Twilio product × a language/framework). This playbook is described as
  "text-only by design ('as opposed to audio or videos')" — Twilio's own
  reported practice weights hard toward written explainer/tutorial content
  and treats video as out of scope for this team, a useful counterpoint to
  assuming video is a default format. — [The Developer Content Playbook that
  Fuels Twilio's PLG at Scale, Decibel VC](https://www.decibel.vc/articles/the-developer-content-playbook-that-fuels-twilios-plg-at-scale)
- **Stripe/Twilio general positioning** — a secondary source ("3 developer
  marketing strategies with examples from Stripe & Twilio") reinforces that
  developers "evaluate products by using them," not by watching demos, as
  the underlying reason docs/tutorials outperform video-first strategies —
  though this article didn't substantiate a specific format-decision rule
  when fetched directly, so treat as directional color, not a verified
  framework. — [hackmamba.io/developer-marketing/developer-marketing-strategy](https://hackmamba.io/developer-marketing/developer-marketing-strategy/)

### Synthesized decision signals (cross-source convergence)

| Signal in the angle | Converging sources point toward |
|---|---|
| Audience hasn't yet recognized the problem / broad reach and shareability matter | Video or broad blog post (Kevin Lewis; DuVander's TOFU) |
| Angle requires copy-paste code, step-by-step technical depth, reference value | Long-form written technical explainer (Sridharan; Twilio/Makai; DuVander's MOFU) |
| Angle is about *why this matters* / architecture fit, aimed at an already-searching technical evaluator | Long-form explainer or comparison, still written (Draft.dev "persuasive writing"; Barrera) |
| Angle needs to help someone justify a purchase internally / make an economic case | Short sales brief / one-pager / deck (Gonto & Tittarelli's "internal sale"; Dock.us/Solari) |
| Angle is a visual, sequential, hands-on demonstration | Video / demo script (Draft.dev; Sridharan) |
| Angle is entertainment-adjacent or lacks concrete informational payoff | Weak fit for developer audiences in *any* format (Draft.dev, Sridharan warn devs reject "marketing fluff" regardless of medium) |

### Gaps and caveats

No source offered a single named "decision tree" comparing all three formats
simultaneously; the closest is Gonto/Tittarelli's three-stage funnel, which
maps cleanly but uses different stage names (Exploration/Demo/Internal Sale)
than TOFU/MOFU/BOFU. Several promising leads (contentlab.io's downloadable
framework, Tessa Kriesel's DevRel strategy piece, devrel.co) either gated the
matrix behind a PDF, lacked explicit format-selection logic, or the domain is
now dead (devrel.co redirects to a parked page as of this research).
Verification for this angle rested on single-fetch extraction plus identity
verification of the four most-quoted individuals (Sridharan, Gonto, Lewis,
Makai — all confirmed as real practitioners with the stated roles); treat
direct quotes as reliable but treat "X% of teams do Y"-style statistics
(e.g., Draft.dev's reported "62% of developers prefer video," and the
HubSpot video-ROI stat cited secondhand by Lewis) as unverified beyond their
single reporting source.

## 5. Prompting an LLM for structured, gradeable ideation

### Define an explicit output contract

Models don't respect structure unless told exactly what "correct" looks
like; the fix is to combine a schema definition, an example, and strict
formatting rules directly in the prompt, naming fields clearly with
descriptions. OpenAI's structured-outputs guidance is explicit: "Name keys
clearly and intuitively," give important keys titles/descriptions, and set
`additionalProperties: false` so the model cannot smuggle in fields you
didn't ask for. — [MightyBot, Best Structured Prompt Formats for LLMs,
Ranked](https://mightybot.ai/blog/best-structured-prompt-formats-for-llms/),
[OpenAI, Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

### Enforce the schema in code, not just in the prompt

Even a well-schema-shaped prompt isn't perfect — the consistent
recommendation is to never rely on the prompt alone and to validate
structured output in code before use. The two dominant production patterns:
(a) provider-level strict structured outputs / JSON-schema-constrained
decoding, which OpenAI reports as "~99%+ reliable" when `strict: true` is
set; and (b) the `Instructor` library pattern — define the schema as a
Pydantic model, patch the LLM client to enforce it, and automatically retry
with the validation error fed back to the model when a field fails
validation. — [OpenAI, Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs),
[python.useinstructor.com](https://python.useinstructor.com/),
[Pydantic, How to Use Pydantic for LLMs](https://pydantic.dev/articles/llm-intro)

### Force traceability to source material — make citation a required step, not a hope

Best-evidenced part of this angle's research.

- **Anthropic's guidance for reducing hallucination** gives a concrete,
  prompt-level technique: for tasks grounded in long documents, ask the
  model to extract word-for-word quotes first, before performing the actual
  task — this "grounds its responses in the actual text, reducing
  hallucinations." A second, more directly applicable pattern —
  **verify-then-retract**: have the model cite a quote/source for every
  claim, and "if you can't find a supporting quote for a claim, remove that
  claim... and mark where it was removed," plus an "external knowledge
  restriction" instruction to restrict the model to only the provided
  documents. — [Claude Docs, Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- **Anthropic's Citations API** productionizes the same idea: it chunks
  source documents and forces every generated claim to carry a reference
  back to the specific sentence(s) it came from. One customer, Endex,
  reported "source hallucinations dropping from 10% to 0% with a 20%
  increase in references per response" once this was enforced structurally
  instead of only via prompt instructions. — [Anthropic, Introducing
  Citations on the Anthropic API](https://claude.com/blog/introducing-citations-api)
- The academic version is **Chain-of-Verification (CoVe)**: draft an answer,
  generate independent verification questions against it, answer those
  questions separately (so answers aren't biased by the draft), then produce
  a corrected final answer — shown to reduce hallucination versus zero-shot,
  few-shot, and chain-of-thought baselines across list-based and long-form
  generation tasks. — [Dhuliawala et al., "Chain-of-Verification Reduces
  Hallucination in Large Language Models," arXiv:2309.11495](https://arxiv.org/abs/2309.11495)
- **RAG-prompting guides** converge on the same three moves for any
  "ground this in a document set" task: answer only from the provided
  context, give an explicit fallback for when the context doesn't support an
  answer, and require citing the specific source document per claim. —
  [AWS Prescriptive Guidance, Grounding and Retrieval Augmented
  Generation](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-serverless/grounding-and-rag.html),
  [StackAI, Prompt Engineering for RAG Pipelines](https://www.stackai.com/blog/prompt-engineering-for-rag-pipelines-the-complete-guide-to-prompt-engineering-for-retrieval-augmented-generation)

### Avoid vague, generic filler ideas — specificity constraints and paired examples, not open-ended brainstorming

Vagueness in the *instruction* produces vagueness in the *output*: "avoid
imprecise language," replace ambiguity with concrete constraints (OpenAI's
canonical example: "summarize the article" → "summarize the article into a
3-bullet-point list"). — [OpenAI, Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering),
[PromptHub, The Few-Shot Prompting Guide](https://www.prompthub.us/blog/the-few-shot-prompting-guide)

Two techniques specifically target generic/filler ideation output:

- **Few-shot examples constrain the output space** more effectively than
  abstract description — "examples beat explanations" for anchoring format
  and content specificity, showing the model what counts as an acceptable
  instance in this domain rather than leaving it to infer from a generic
  definition.
- **Paired good/bad examples** are explicitly recommended for exactly this
  failure mode — a prompt can show a negative example alongside a positive
  one so the model learns the boundary between acceptable and generic/
  rejected output, though the examples should be interleaved rather than
  grouped (grouping can bias the model toward whichever cluster it saw
  last).

### Make the proposals gradeable — write rubric criteria the way an LLM-as-judge prompt would

A working rubric-based prompt has four parts: a criterion stated in the
domain's own vocabulary (not generic ML language — e.g., "every factual
claim in the response is directly and explicitly supported by the retrieved
context," not "is it accurate?"), an explicit reasoning structure that
forces enumerating discrete units before scoring, a scoring rule that maps
that reasoning to a deterministic verdict, and an edge-case clause; vague
rubrics produce vague verdicts at scale. — [SurePrompts, LLM-as-Judge: A
Practical Guide to Automating Prompt Evaluation](https://sureprompts.com/blog/llm-as-judge-prompting-guide),
[Adnan Masood, Rubric-Based Evaluations & LLM-as-a-Judge](https://medium.com/@adnanmasood/rubric-based-evals-llm-as-a-judge-methodologies-and-empirical-validation-in-domain-context-71936b989e80)

Two further, more specific findings: low-precision scales (binary/3-point
pass-fail per criterion) produce more consistent grading than fine-grained
1–10 scales (Databricks research, cited via [Promptfoo,
G-Eval](https://www.promptfoo.dev/docs/configuration/expected-outputs/model-graded/g-eval/) —
note this is a secondhand citation of the Databricks finding, not a direct
fetch of Databricks' own material); and calibration matters — showing the
grader worked examples with an explicit quality verdict attached locks in
the acceptable/unacceptable boundary far better than describing it in the
abstract (SurePrompts).

### Summary checklist

| Best practice | Source |
|---|---|
| Closed schema, named fields, no extra fields | [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) |
| Schema enforced in code (Pydantic model), not prompt alone | [Instructor](https://python.useinstructor.com/), [Pydantic for LLMs](https://pydantic.dev/articles/llm-intro) |
| Extract supporting quote/passage *before* writing the claim | [Claude Docs, Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| Retract the claim if no supporting passage exists | [Claude Docs, Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations); [CoVe, arXiv:2309.11495](https://arxiv.org/abs/2309.11495) |
| Restrict to provided context only, no outside knowledge | [Claude Docs](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations); [AWS RAG guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-serverless/grounding-and-rag.html) |
| Paired good/bad few-shot example embedded in the prompt itself | [PromptHub, Few-Shot Guide](https://www.prompthub.us/blog/the-few-shot-prompting-guide) |
| Rubric criteria in domain vocabulary, gradeable as pass/fail | [SurePrompts LLM-as-Judge guide](https://sureprompts.com/blog/llm-as-judge-prompting-guide); [Promptfoo G-Eval](https://www.promptfoo.dev/docs/configuration/expected-outputs/model-graded/g-eval/) |
