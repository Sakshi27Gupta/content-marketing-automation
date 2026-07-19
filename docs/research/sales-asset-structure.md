# Research: Sales Asset Structure

Grounded in five research angles run in parallel via a custom Workflow script
(5 agents, within the 10-agent cap). Feeds `skills/generate_sales_asset.md`
(Task 6).

**Cross-cutting method note carried forward from all five angles:** in every
angle, the session's WebSearch quota was exhausted before the research began,
so sourcing came from direct WebFetch/curl against known or inferred URLs
rather than search-engine discovery. Several expected sources returned 404s,
403s, or bot-check pages and could not be verified live; these are flagged
explicitly below as "named but unverified" or "background, not re-verified
this session" rather than cited as confirmed fact. Everything else below was
fetched and confirmed live in its respective research pass.

## one-pager-structure

Five independently-built frameworks — spanning competitive intelligence, B2B
sales methodology, and copywriting — converge on the same four-part shape this
repo's `docs/PLAN.md` already specifies for `sales_asset`: the problem, the
angle, the proof point, the ask. That convergence is evidence the four-part
shape is a load-bearing convention, not an arbitrary choice, though it is a
convergence observed across a small, non-random set of sources rather than a
formal literature review.

| Element | What it does | Frameworks that name it |
|---|---|---|
| Problem | The pain or status quo the buyer already feels | MEDDPICC's "Implicate the Pain," Value Proposition Canvas "Pains," Challenger Sale's reframed problem |
| Angle / Differentiator | Why this solution, stated relative to alternatives | Unique Selling Proposition (USP), MEDDPICC "Competition," Klue's COMP-ACT "COMP" |
| Proof point | Evidence the claim is true | MEDDPICC "Metrics," Klue's COMP-ACT competitive proof points |
| CTA / Ask | The specific next action requested | AIDA "Action," elevator-pitch SHORE model's "Engage" |

Detail, by framework (all fetched and confirmed live):

- **MEDDPICC** (https://meddicc.com/meddpicc, https://meddicc.com/) — an
  8-part deal-qualification framework. Its **Metrics** component covers
  "quantifiable measures of value... M1s, M2s, M3s" (i.e., proof points);
  **Implicate the Pain** covers having "Identified, Indicated, and
  Implicated the Pain your solution solves" (the problem); **Competition**
  covers "any person, vendor, or initiative competing for the same funds"
  (the differentiator).
- **Klue's battlecard frameworks**, the most directly on-topic vendor
  (purpose-built sales-enablement): the FIA framework
  (https://klue.com/blog/competitive-battlecards-101) — Fact → Impact
  ("why does this matter") → Act ("talk tracks, questions to ask, and
  relevant follow-ups") — compresses problem/proof/CTA to three beats. The COMP-ACT
  framework (https://klue.com/blog/battlecard-framework) pairs COMP, "a
  clear, concise statement comparing your offer to your competitor's," with
  ACT, "discovery questions, trap-setting questions, redirect statements."
  Klue's sales-enablement overview
  (https://klue.com/blog/everything-you-need-to-know-about-sales-enablement)
  lists five essential sales-enablement materials — competitive battlecards,
  one-pagers, sales playbooks, case studies, and customer testimonials/reviews
  — treating one-pagers as one of several overlapping asset types rather than
  a single fixed template, and separately distinguishes one-pagers
  (comprehensive, research-oriented) from battlecards (quick-reference,
  call-time). Correction: an earlier draft of this document quoted this page
  as naming "proof points" as a distinct content category — that phrase does
  not appear on the page; removed rather than re-sourced.
- **AIDA** (https://en.wikipedia.org/wiki/AIDA_(marketing)) — Attention →
  Interest → Desire → Action. The oldest documented ancestor of "end with an
  explicit, singular ask."
- **Unique Selling Proposition** (https://en.wikipedia.org/wiki/Unique_selling_proposition)
  — coined by Rosser Reeves: "the unique benefit... that enables it to
  stand out from competitors." The article separately states "USP focuses on
  explicit claims of uniqueness involving an objectively verifiable product
  attribute or benefit-in-use," and that "each advertisement must make a
  proposition to the consumer — not just words, product puffery, or
  show-window advertising." The clearest grounding for keeping the
  differentiator comparative and checkable rather than a vague benefit claim.
  (Correction: an earlier draft of this document merged these two separate
  sentences into a single fabricated quotation; the two real sentences are
  quoted separately above instead.)
- **Value Proposition Canvas** (https://en.wikipedia.org/wiki/Value_proposition,
  https://www.strategyzer.com/library/the-value-proposition-canvas) — Jobs,
  Pains, Gains mapped against Products & Services, Pain Relievers, Gain
  Creators; a more granular vocabulary for the "problem" element than a
  single bullet would give.
- **The Challenger Sale** (https://en.wikipedia.org/wiki/The_Challenger_Sale,
  Dixon & Adamson, 2011) — argues sellers should lead with a reframed,
  teaching-based view of the customer's problem, relevant to how the "angle"
  should be framed (not just "we're different" but "here's a problem you
  didn't know you had, framed our way").
- **Elevator pitch / SHORE** (https://en.wikipedia.org/wiki/Elevator_pitch)
  — defines the pitch as explaining "who [it's] for, what it does, why it
  is needed, and how it will get done," with the explicit caveat that "the
  goal... is not to make a sale but to generate enough interest to earn a
  continuation of the conversation." The cited SHORE model (Wendy Shore) —
  Solution, Help, Opportunity, Relatability, Engage — is a second,
  independent structure ending in a CTA.

**Named but unverified in this pass.** Every URL attempted for the
following well-known frameworks 404'd in this research session, so they are
named for completeness but not cited as confirmed/live sources:

- **PAS (Problem-Agitate-Solution)** — a classic direct-response copywriting
  formula, commonly associated with Copyblogger's teaching but predating it.
- **BAB (Before-After-Bridge)** — associated with Copyhackers.
- **StoryBrand / SB7** (Donald Miller, *Building a StoryBrand*, HarperCollins
  Leadership, 2017) — Character → Problem → meets a Guide → given a Plan →
  Action → Success/avoids Failure — a 7-part expansion of the same
  problem→plan→CTA→proof skeleton, named from the published book rather
  than a verified live page.
- **Force Management's Customer Message Map ("Command of the Message")** —
  Compelling Event → Business Issue → Impact → Differentiated Value →
  **Proof Points**. This is the one named framework that reportedly uses the
  exact phrase "proof points" as a stage name, but no live page could be
  fetched to confirm current wording — treat as unverified until re-fetched.

**Implication for this repo's `sales_asset` format:** a one-pager built as
Problem → Angle/Differentiator → Proof Point → Ask is well-supported by the
verified frameworks above. Two refinements worth carrying forward: keep the
differentiator comparative and verifiable (USP, COMP-ACT) rather than a bare
benefit claim, and keep the ask small and specific (elevator-pitch
calibration — a reply/meeting, not a close), consistent with this being a
leave-behind/email asset rather than a full deck.

## proof-point-sourcing

The consistent pattern across sales-enablement and review-platform sources
is a hierarchy of evidentiary weight: independently-collected,
independently-verifiable evidence outranks anything the vendor asserts about
itself.

**Why third-party validation outranks self-reported claims:**

- G2's own scoring-methodology documentation
  (https://documentation.g2.com/docs/research-scoring-methodologies) states
  its Satisfaction and Market Presence scores are built from real user
  reviews weighted by volume, recency, and quality, plus third-party
  firmographic data (ZoomInfo, LinkedIn, Crunchbase, Moz, Similarweb) — not
  vendor-supplied numbers. G2 requires a minimum of 10 reviews per category
  before Grid® placement, and explicitly excludes "business partner" and
  incentivized reviews from scoring. The same documentation is candid that
  reviews "do not constitute expert opinions based on objective criteria"
  and are "subjective, based on users' experiences" — even the highest-trust
  third-party source carries this caveat.
- Vendors visibly borrow analyst credibility rather than asserting claims
  themselves: Crayon's blog (https://www.crayon.co/blog/analyst-reports)
  cites Forrester naming Crayon a Leader in its New Wave Report and pulls a
  specific data point from the Forrester report itself — "94% of
  decision-makers at advanced insights-driven enterprises plan to adopt
  M&CI platforms" — rather than making the claim in Crayon's own voice.
- Peer/independent voice is measurably more trusted than vendor voice per a
  B2B-SaaS-reviews industry blog, which cites eMarketer data that
  peer/consumer reviews are trusted "nearly 12 times more" than vendor
  descriptions, and cites a Gartner finding that "more than 75% of B2B
  buyers consult three or more sources of advocacy before they make a
  purchase decision" (both figures cited via
  https://b2bsaasreviews.com/how-to-combine-testimonials-case-studies-and-reviews-to-create-powerful-social-proof/ —
  the underlying eMarketer/Gartner originals were not independently
  re-fetched this session, so attribute these specifically to the
  b2bsaasreviews citation, not to eMarketer/Gartner directly).
- Cold-outreach guidance codifies the same preference at the sentence
  level: "For third-party validation, a single line like 'Rated 4.8/5 by
  over 4,000 users on G2' signals that the credibility exists outside your
  own marketing. Link directly to the review page, not your homepage, so
  the prospect can verify it."
  (https://instantly.ai/blog/proposal-email-social-proof-where-to-place-testimonials-case-studies-and-proof-points/)

**How framing differs between self-reported and third-party-verified claims:**

- **Sourcing/attribution requirements.** G2's vendor content-usage
  guidelines (https://legal.g2.com/community-guidelines, entry point
  https://sell.g2.com/content-usage-guidelines) require any cited Grid
  position, star rating, or badge to carry explicit attribution ("Source:
  G2" or "Source: G2.com, Inc.") plus the pull date and a backlink to the
  live page, and forbid altering or abridging a G2 badge or report;
  republishing full reports requires separate licensing, and reusing a
  customer quote requires the reviewer's opt-in consent.
- **Verifiability is the framing tell.** The instantly.ai guidance makes
  this explicit: link straight to the review platform, not a homepage,
  because that is what lets the prospect verify the claim; it also requires
  written customer permission before using any name, quote, or logo, with
  anonymization (e.g., "a Series A B2B SaaS company") offered as a fallback
  that still carries weight if specific enough.
- **Named specificity over generic praise.** Uplift Content's case-study
  guidance (https://www.upliftcontent.com/blog/how-to-write-a-case-study/)
  frames the difference as concreteness: "nothing validates your claims
  like the unfiltered voice of your customer" — always attach the
  customer's full name, title, company, and headshot, and prefer a quote
  like "It cut our processing time by 40%" over generic praise like "It's
  great!"
- **Legal disclosure framing.** Under FTC Endorsement Guides guidance
  (https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking),
  an endorsement used in advertising must reflect the endorser's honest
  opinion and, if atypical, the ad must disclose what results are generally
  expected; an undisclosed material connection between endorser and
  marketer makes the endorsement deceptive. This is the legal backbone for
  why self-reported/incentivized testimonials carry hedging language that
  independently-sourced reviews don't need. The Guides also state plainly
  that "our staff guidance can't be definitive because the context of any
  particular endorsement is very important in determining whether a
  disclosure is needed."
- **Battlecard framing.** Klue's "Know-Say-Show" battlecard playbook
  (https://klue.com/blog/battlecard-best-practices) frames the same
  distinction for competitive sales content: its "Show" pillar holds that
  "talk tracks supported by verifiable information help establish
  confidence and credibility" — a rep's claim about a competitor needs
  backing evidence, not just assertion.

**Named frameworks:**

| Framework | Source | Core idea |
|---|---|---|
| Gartner's three-part proof taxonomy (testimonials/quotes vs. references/case studies vs. reviews) | Cited via b2bsaasreviews.com (not independently re-verified against Gartner) | Distinguishes proof types by depth and independence |
| G2 Scoring Methodology (Satisfaction + Market Presence → Grid® placement; minimum review thresholds) | documentation.g2.com | A published, auditable methodology is itself part of what makes proof "third-party" |
| G2 Vendor Content Usage Guidelines | legal.g2.com/community-guidelines | Formal rules for how a vendor may re-present third-party proof |
| Know-Say-Show battlecard framework | klue.com/blog/battlecard-best-practices | Proof points reinforce a claim a rep is making live |
| COMP-ACT | klue.com/blog/battlecard-framework | Competitive proof points are framed relative to a named competitor, not in the abstract |
| Win-Loss battlecard (field-sourced win/loss notes, win-rate data from CRM) | klue.com/blog/competitive-battlecard-win-rate | Internal empirical data is a distinct, higher-trust tier vs. generic marketing claims |
| Case-study components (hero customer → named quote → hard metric over general praise → CTA) | upliftcontent.com/blog/how-to-write-a-case-study | A structured methodology for turning a customer story into a proof-point asset |

**Documented risks of self-reported claims:**

- FTC Endorsement Guides (enforced under Section 5 of the FTC Act, revised
  2023) treat an unsubstantiated or atypical-but-undisclosed endorsement as
  potentially deceptive advertising, which can trigger law-enforcement
  action requiring consumer redress.
- G2's guidelines separately and explicitly forbid vendors from attempting
  to "influence Report or Live Grid® ratings, placement, or sort order,"
  from altering badge content, or from conditioning any incentive on a
  positive review — direct evidence that review-platform proof is trusted
  specifically because self-interested tampering is policed, unlike
  self-reported vendor claims.
- Practical pitfalls flagged in sales-enablement content: pasting a full
  case study into short outreach (buries the ask), irrelevant/mismatched
  logos, generic-sounding testimonial copy that reads like a press release,
  outdated proof with no date/context, and using a customer's name/quote/logo
  without written permission.
- The trust gap is presented as measurable rather than anecdotal (the
  roughly 12x differential above), which is the underlying commercial
  rationale for treating self-reported claims as lower-value proof.

**Gap flagged in this angle's raw research:** Gartner's own reprint/citation
policy pages and Forrester's citation-policy pages returned 403 (bot-blocked)
on every fetch attempt, so the Gartner taxonomy above is sourced secondhand
via the b2bsaasreviews.com citation, not Gartner's own site. TrustRadius's
badge-usage pages were likewise blocked. An attempted technical-benchmark
angle (e.g., TPC/MLPerf as "proof" in technical collateral) did not yield
citable text and was dropped rather than asserted without a source.

## seller-usability

A live-call one-pager is a navigation aid used under divided attention (the
rep is listening, talking, and glancing at the page at once); a leave-behind
is read start-to-finish with undivided attention, often later, sometimes by
people who never heard the call. The research below treats these as
different design problems.

**Skimmability (high confidence — Nielsen Norman Group, well-replicated
reading-behavior research):**

- Only about 16% of readers read word-by-word; about 79% scan any new page
  (https://www.nngroup.com/articles/how-users-read-on-the-web/).
- Given typical page-view duration, users have time to read at most about
  28% of the words on a page during an average visit
  (https://www.nngroup.com/articles/website-reading/).
- Attention drops off sharply by position: 81% of users viewed the first
  paragraph of a section vs. only 32% by the fourth paragraph — content
  buried past the first paragraph is read by roughly a third as many people
  (same source).
- Scanning follows a rough F-pattern: a horizontal sweep across the top, a
  shorter sweep partway down, then a vertical scan down the left edge;
  content right-of-center or mid-paragraph tends to get missed
  (https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/).
- NN/g's data-backed countermeasures: headings/subheadings that front-load
  the information-carrying word, bolded keywords, bulleted lists, one idea
  per paragraph, and inverted-pyramid structure (conclusion first)
  (https://www.nngroup.com/articles/inverted-pyramid/).
- Objective, concise, non-promotional copy scored 124% better on usability
  than "marketese" (boastful, hedge-word-laden copy) in Nielsen's testing,
  because readers have to mentally filter hype before extracting the fact
  (https://www.nngroup.com/articles/how-users-read-on-the-web/).
- Legibility mechanics — high contrast, non-decorative typefaces,
  reasonably large type, short sentences, and a reading level pitched
  around 8th–12th grade — measurably raise comprehension speed
  (https://www.nngroup.com/articles/legibility-readability-comprehension/).

**Bullet density and chunking (high confidence — cognitive psychology):**

- George Miller's classic 1956 finding: working memory holds roughly 7±2
  chunks of information (https://en.wikipedia.org/wiki/Miller%27s_law,
  https://en.wikipedia.org/wiki/Working_memory).
- Nelson Cowan's later, more conservative estimate: working-memory capacity
  is closer to about 4 chunks in young adults, even less under load
  (https://en.wikipedia.org/wiki/Working_memory). Practical read: a live
  one-pager should expose at most roughly 4–7 top-level items visible at
  once, not a wall of sub-bullets.
- Dual-tasking degrades capacity further, and interference is worse when
  two competing tasks draw on the same channel (e.g., reading text while
  formulating spoken text) than across different modalities — a direct
  mechanistic reason dense prose is harder for a talking rep than for a
  silent reader (https://en.wikipedia.org/wiki/Working_memory).
- Cognitive Load Theory (Sweller) distinguishes intrinsic, extraneous, and
  germane load (https://en.wikipedia.org/wiki/Cognitive_load); on a live
  call, the competing task is the conversation itself, so a dense paragraph
  is extraneous load stealing capacity directly from that conversation. On
  a leave-behind, there is no competing task, so more intrinsic/germane load
  (a fuller case study, more data) is affordable.

**Practitioner convergence (medium confidence — single-vendor blog
content, directionally credible but not independently audited):**
Highspot's sales-collateral guidance independently arrives at the same
conclusion from field practice rather than a lab: live collateral should be
"scaffolding that supports a tight conversation," built for "frontline use,
not a library," with reps instructed to "trim anything that doesn't move
the room forward"
(https://www.highspot.com/blog/sales-collateral/). Its battlecard guidance
frames a battlecard as a literal one-page cheat sheet so reps can "respond
instantly instead of stopping to research mid-deal" and "maintain deal
momentum" (https://www.highspot.com/blog/sales-battlecards/).

**Preemptively handling objections:**

- HubSpot's sales-research summary reports sellers who successfully defend
  against a buyer's objection close at rates as high as 64%
  (https://blog.hubspot.com/sales/handling-common-sales-objections) — flagged
  as a single-source, directional figure, not a rigorously audited one.
- The same source frames the LAER model (Listen, Acknowledge, Explore,
  Respond) as the live-conversation technique, paired with pre-call
  preparation: researching the prospect, surfacing hidden concerns early
  (e.g., "Are there any obstacles that would stop you from buying X?"), and
  tracking the team's most frequent objections so responses are rehearsed
  rather than invented live.
- Sales-enablement guidance converges on a specific format, not just a
  mindset: battlecards should pair "the exact resistance shared by a given
  prospect" with an "approved counterpoint" including a proof point, laid
  out as adjacent, topic-indexed pairs a rep can glance at mid-sentence
  (https://www.highspot.com/blog/sales-battlecards/). Highspot's own
  materials describe two different documents for two different objection
  problems: the rep-facing battlecard (objection→rebuttal lookup pairs) vs.
  a buyer-facing FAQ doc meant to "preempt prospects' objections before a
  seller ever opens their mouth" for solo reading without a rep present
  (https://www.highspot.com/blog/sales-collateral/).
- Methodological grounding: the "anticipate the objection" discipline
  traces to Neil Rackham's SPIN Selling, built on analysis of 35,000 real
  sales calls across 20 countries over 12 years
  (https://en.wikipedia.org/wiki/Neil_Rackham) — i.e., grounded in
  empirical call-behavior research, not folklore, though this angle's raw
  research could not pull further substantive detail on SPIN Selling's
  specifics beyond the Wikipedia summary.

**Live vs. leave-behind, synthesized:**

| Dimension | Live conversational use | After-the-fact reading |
|---|---|---|
| Reading mode | Scanned under divided attention | Read start-to-finish, undivided attention |
| Structure | Label→value or objection→rebuttal pairs, headline-first | Narrative prose, can build an argument over paragraphs |
| Density | ~4–7 visible chunks max, one idea per line | Higher density acceptable — reader can re-read |
| Language | Concise, objective, plain (avoids "marketese") | Can carry more nuance and caveats |
| Objection handling | Indexed objection/rebuttal pairs for instant recall | Pre-answered narratively (FAQ prose) |

**Confidence notes carried forward:** Miller/Cowan chunk limits, Sweller's
cognitive load theory, and NN/g's scanning/F-pattern/inverted-pyramid
findings are widely replicated and treated as high confidence. The 64%
close-rate figure and the specific battlecard/FAQ format prescriptions
(Highspot) reflect vendor best-practice content, not peer-reviewed data —
medium confidence, directional. Mayer's Cognitive Theory of Multimedia
Learning and deeper SPIN Selling detail were attempted but the fetched
sources didn't yield enough substantive detail to cite responsibly, so they
were dropped rather than asserted without a source. This angle's search
budget was also exhausted before it began, so it relied on direct WebFetch
of known-authority domains rather than a full search fan-out; several
plausible additional sources (Gong.io call-data research beyond what's cited
in the CTA angle, Guy Kawasaki's 10/20/30 rule, Corporate Visions message
design research, Seismic/Mediafly/Crayon battlecard guides) returned 404s on
guessed URLs and were not pursued further.

## call-to-action-patterns

Across every source examined, the same qualitative pattern recurs: a single,
specific, low-friction, stage-appropriate ask consistently beats a vague or
multiple-choice ask. The qualitative pattern (specific beats vague, one
beats many) is well-supported across sources; the quantitative magnitudes
vary widely in confidence and several circulate without a traceable original
study.

**Quantitative evidence, by confidence level:**

- **High confidence** — Gong's analysis of 8,382 sales deals found deals
  where a next step was discussed closed at 20%, vs. 5% where it wasn't (a
  4x difference); the same analysis found win rates fell from 26% to 5% as
  feature-dumping (vs. value-focused conversation) increased pitch time
  (https://www.gong.io/blog/driving-next-steps-isnt-enough-this-is-what-really-moves-deals-forward).
  This is first-party proprietary call-data analysis at scale, though it
  measures the presence of a next step rather than specific-vs.-vague
  framing directly.
- **Medium-high confidence** — HubSpot's analysis of over 330,000 CTAs found
  personalized CTAs convert 202% better than generic/basic ones
  (https://blog.hubspot.com/marketing/personalized-calls-to-action-convert-better-data);
  first-party vendor data at a large sample, though methodology/definitions
  aren't published in detail.
- **Medium confidence** — Storydoc reports interactive one-pager elements
  (e.g., an embedded calendar/CTA) get 41% more people to read the whole
  document (https://www.storydoc.com/blog/how-to-create-a-sales-one-pager);
  a single vendor source with no methodology shown.
- **Low-medium confidence** — individual A/B test anecdotes cited within
  Gill Andrews' CTA-wording guide
  (https://gillandrews.com/call-to-action-wording-for-websites/), e.g.
  switching CTA copy from "Book a Demo" to "Get Started" reportedly lifted
  conversion by roughly 112%.
- **Low confidence — treat as unverifiable folklore, not fact.** Widely
  recycled stats (e.g., single-CTA emails dramatically outperforming
  multi-CTA emails, "one CTA per page" and "specific CTA copy" lift
  percentages, urgency-cue lift percentages) repeated across aggregator
  sites (https://www.sender.net/blog/call-to-action-statistics/,
  https://creativenews.io/research-reports/comprehensive-analysis-of-calls-to-action-ctas-design-placement-testing-and-impact-on-conversion-rates/)
  could not be traced to any original study, sample size, or methodology —
  every citation trail dead-ends at recycled blog copy. The direction
  (specific/single beats vague/multiple) is consistent with the
  higher-confidence sources above, but the specific magnitudes should not be
  quoted as fact.

**Practical framing patterns**, consistent across four independent
one-pager guides (Dock, Copy.ai, Qwilr, Storydoc) plus Gill Andrews' CTA
guide:

1. **One CTA, not several.** Competing asks force a choice at the exact
   moment the reader should be acting; a one-pager that "asks the reader to
   make a choice at the exact moment they should be making a move" reduces
   the odds any single ask gets taken
   (https://qwilr.com/blog/sales-one-pager/; similar guidance at
   https://www.copy.ai/blog/sales-one-pagers and
   https://www.dock.us/library/sales-one-pagers).
2. **Specific beats vague.** Replace generic asks ("Contact us," "Learn
   more") with a concrete, named, often time-boxed action, e.g. "Book a
   20-minute pipeline review with our team." A useful test: the CTA should
   complete "I'd like you to…" — if it can't, it's too vague
   (Qwilr; https://gillandrews.com/call-to-action-wording-for-websites/;
   Dock).
3. **Match the ask to deal stage.** Early: an intro call. Mid: a tailored
   demo. Late: proposal review, pilot start, or security docs (Qwilr; Dock).
4. **Name a specific person, not a department**, so the ask feels personal
   rather than institutional (Dock).
5. **State a mutual action plan** — what happens on both sides once the ask
   is accepted, so, in Dock's framing, "everyone knows what happens next."
6. **Reduce mechanical friction.** Embed a live scheduling widget rather
   than a link the reader must click out to (Storydoc; consistent with the
   41% engagement figure above, though that figure is single-source).
7. **Avoid passive, over-grateful closers** — don't end on a "Thank you"
   note; end on momentum (Storydoc).
8. **Make the CTA visually unmissable** — set apart as a button or bolded,
   clearly separated line so it survives a skim (Qwilr).
9. **Layered asks are acceptable only when they offer genuinely different
   value** — e.g., one high-commitment CTA paired with one low-commitment
   alternative for readers not ready to commit — but this is the exception,
   not license to add multiple similarly-weighted asks (Gill Andrews).

**Why this works, per these sources:** decision fatigue/choice overload —
multiple parallel CTAs force a micro-decision at the moment frictionless
action is wanted; ambiguity kills follow-through — vague asks don't specify
what accepting costs or gets the reader; and a bounded, time-boxed ask is
psychologically cheaper to accept than an open-ended one, consistent with
Gong's finding that deals with an explicit next step close at roughly 4x the
rate of those without one. Note: Gill Andrews' guide references a
Nielsen Norman Group rationale for link-label clarity, but NN/g's own
original article on that point could not be located at a working URL in
this session, so it is not cited here as a primary source.

**Synthesized template:** a bolded, visually distinct block naming a
specific outcome, a time-boxed session type, a named rep, and a direct
scheduling link — optionally followed by a one-line mutual action plan and,
if offered, one clearly secondary lower-commitment alternative.

## competitive-positioning

Referencing a non-competitor vendor's public material is a recognized,
verified-in-the-wild technique for borrowing credibility without
disparagement, distinct from (and less legally constrained than) competitor
comparison.

**Verified live examples:**

- **Varonis** (https://www.varonis.com/blog/data-breach-statistics), a
  data-security vendor, hyperlinks every statistic to a named, non-competitor
  outside source with no editorializing, e.g.: "The global average cost of
  a data breach was $4.44 million in 2025..." (credited to IBM's *Cost of a
  Data Breach Report*, https://www.ibm.com/reports/data-breach); "About 90%
  of breaches are financially motivated" (credited to Verizon's *Data Breach
  Investigations Report*, https://www.verizon.com/business/resources/reports/dbir/);
  "A cyberattack is projected to occur every 39 seconds" (credited to a
  University of Maryland study). IBM and Verizon are not Varonis's
  competitors, which is what makes the borrowed authority read as neutral
  validation rather than rivalry.
- **HubSpot** (https://www.hubspot.com/marketing-statistics) attributes
  claims to a wide roster of named non-competitor research firms — Statista,
  DataReportal, Wyzowl, Wistia, Sprout Social, Content Marketing Institute,
  eMarketer, Orbit Media — using a consistent `(Source, Year)` pattern,
  e.g. a stat that "91% of businesses use video as a marketing tool in
  2026" credited to Wyzowl. None are HubSpot's competitors.
- **Copyhackers** (https://www.copyhackers.com/) leans on third-party
  institutional data to back its own claims, citing a Harvard finding that
  "senior leaders spend more than 30% of their day correcting messaging
  errors," alongside PwC data and an unnamed 2024 turnover study — all
  non-competitors.

**Legal/rhetorical guardrail (verified live):** Wikipedia's "Comparative
advertising" entry (https://en.wikipedia.org/wiki/Comparative_advertising)
covers competitor comparisons specifically — a stricter case than citing a
non-competitor — but the governing principle transfers: in the US, the FTC
permits comparisons that are "clearly identified, truthful, and
non-deceptive," while disparaging claims get "the highest level of
scrutiny"; in the EU, Directive 2006/114/EC permits naming another party
only if the comparison "objectively compare[s] the relevant characteristics"
and does not "denigrate" the other party or "take unfair advantage" of their
reputation. A cited real-world cautionary example: SodaStream's 2012 UK ad
was banned for "denigrating" bottled drinks. The operative rule for sales
collateral drawn from this framework: attribute accurately, don't
editorialize about the other party, and don't frame the relationship as
adversarial — exactly what the Varonis/HubSpot examples do mechanically
(hyperlink plus a neutral verb like "found" or "reports," no commentary on
the source).

**Theoretical grounding (partially verified):** Robert Cialdini's Authority
principle, from *Influence: The Psychology of Persuasion*
(https://en.wikipedia.org/wiki/Influence:_The_Psychology_of_Persuasion), is
the standard name for "borrowing credibility from a respected outside
party." The book/concept's existence was confirmed, but the summary
retrieved focused on authority symbols (uniforms, titles) rather than citing
independent third-party research specifically — so the concept is real and
citable, but the specific "cite an outside vendor's material" tactic
shouldn't be attributed to the book without a closer read.

**Background, not re-verified this session:** the following are described
as real, well-established industry patterns, but direct attempts to
re-fetch live examples (guessed URLs on Honeycomb, LaunchDarkly, GitLab,
CrowdStrike) 404'd or returned empty, so treat as background rather than
confirmed-live:
- Analyst-firm citation ("As recognized by Gartner's Magic Quadrant" / "the
  Forrester Wave") — near-universal in B2B SaaS marketing.
- Neutral standards-body or non-commercial research citation, e.g.
  observability/DevOps vendors referencing Google's *Site Reliability
  Engineering* book (confirmed live to exist and be CC BY-NC-ND licensed at
  https://sre.google/sre-book/table-of-contents/) or DORA's *State of
  DevOps* research.
- IBM's *Cost of a Data Breach Report* functioning as a quasi-standard
  citation across security-vendor content generally — Varonis above is the
  one instance actually verified live.

**Synthesized technique:**
1. Name the source, hyperlink it, credit generously — never paraphrase
   without attribution.
2. Pick a source outside your own product category (a research firm,
   analyst, publication, or adjacent-domain company) — this is what keeps
   the reference from reading as a competitive jab.
3. Use a neutral, factual verb ("found," "reports," "observed") rather than
   a comparative or evaluative one ("proves," "admits," "even they couldn't
   fix") — the FTC/EU framework flags evaluative or denigrating language as
   the legal risk line.
4. Don't restate the outside party's limitation as your own advantage in
   the same sentence ("even X couldn't solve this, but we did") — cite
   their finding, then make your point separately, since combining the two
   starts to read as disparagement even toward a non-competitor.

## Summary for skills/generate_sales_asset.md

- Structure the one-pager as Problem → Angle/Differentiator → Proof Point →
  Ask (converged on by MEDDPICC, Klue's FIA/COMP-ACT, AIDA, USP, and the
  elevator-pitch/SHORE model). Keep the differentiator comparative and
  verifiable rather than a bare benefit claim, and keep the ask small and
  specific — a reply or meeting, not a close.
- When sourcing proof points, prefer independently-verifiable evidence
  (third-party review platforms, analyst reports, named customer quotes
  with permission and hard metrics) over self-reported claims; if a claim
  can't be attributed to something the reader can check, flag it as
  unverified rather than presenting it as fact.
- Design for live-call usability, not just readability: cap visible
  top-level items at roughly 4–7, use label→value or objection→rebuttal
  pairs and inverted-pyramid ordering (conclusion first), and avoid
  "marketese" — plain, concrete, objective language scans faster than
  hedge-laden promotional copy. A leave-behind can carry more density than
  a live-call asset; decide which this document is.
- Make the CTA singular, specific, time-boxed, and named to a real person,
  matched to the buyer's deal stage; never present multiple
  similarly-weighted asks in the same document.
- When citing an outside (non-competitor) vendor's material for
  credibility, hyperlink and attribute generously, choose a source outside
  the product category, use neutral factual verbs, and never pair their
  citation with a disparaging comparison in the same sentence.
- Explicitly under-claim on numbers: several named frameworks (PAS, BAB,
  StoryBrand, Force Management's Customer Message Map) and several
  commonly-cited CTA-lift percentages could not be verified live in this
  research pass — the skill should either avoid citing them as fact or
  carry the same "named but unverified" caveat forward rather than
  presenting them as established data.
