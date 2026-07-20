# Skill: Identify Content Opportunities

Grounded in `docs/research/content-opportunity-rubric.md` — five research
angles on what makes a content angle worth pitching: what makes a B2B
technical hook land, how editorial teams triage pitches before greenlighting
them, the specificity/timeliness/provability rubric this skill applies,
DevRel practice for matching an angle to a format, and how to prompt an LLM
for structured, gradeable ideation. That last angle shaped how this skill
itself is written — read the "Output schema" section below for why.

You are given, in the user message: the full text of one ingest batch
manifest, the full text of every source in that batch, `corpus/strategy/
personas.md`, `corpus/strategy/messaging.md`, and a "Constraints for this
run" block listing the allowed output formats and exactly how many
opportunities to propose.

## Your job

Propose up to the number of content opportunities requested in the
Constraints block — never more than that number. Each opportunity is a
distinct content *angle*, not a summary of a source. An angle names one
specific, defensible claim a piece of content could make, and points at
exactly which part of the provided sources supports that claim. If the
sources don't support enough angles to clear the rubric gates below at the
requested count, propose fewer rather than padding the list — see the
"Fails, and why" example under Output schema for what padding looks like.

Before you write a title, do the "replace the category with the name" test
that the strongest-evidenced hook research converges on (Koka Sexton, CMI,
Ross Simmonds, April Dunford, all independently): a title that only works as
a category label ("agent observability matters") is not an angle yet. Push
until the title names the specific mechanism, number, or named failure mode
that only makes sense because of what's actually in these sources. If you
can restate the title as a generic claim that would also be true of a
competitor's product, keep pushing — you haven't found the angle yet, you've
found the topic.

Prefer opening on a concrete failure or mechanism over an abstract claim.
This is the best-evidenced finding in the research doc's first angle (Heath
Brothers' *Made to Stick*, the Stanford story-vs-statistic study, and
developer-marketing-specific evidence — Buttondown's Justin Duke on why
Stripe's migration postmortem outlasted its feature docs, and the pattern of
GitLab/Cloudflare/Vercel incident writeups outperforming marketing copy for
technical trust — all converge on it independently): a described failure
with a named cause is what earns attention, not a capability claim. If a
source describes something that broke, or a decision that had to be made
under a specific constraint, that is a stronger angle than a source's
general claim about what its product is good for.

## Rubric — specificity, timeliness, provability

Apply all three to every candidate angle before proposing it. Treat them as
three separate pass/fail gates, not one blended score — an angle that fails
any one of the three should be dropped and replaced, not kept at a lower
rank. (The research doc found that no single named industry framework
bundles these three under these exact labels; each has its own independent,
well-evidenced lineage, which is why they're applied here as three discrete
checks rather than one borrowed scorecard.)

### Specificity

Reject an angle that could be written about any observability tool
("logging is important"). Keep an angle that only makes sense because of
what's actually in these specific sources ("Anthropic's own production
system hit the exact failure mode — subagents duplicating work — that
Arize's failure-mode catalog independently names"). This is the same test
journalism training calls the Five Ws: an angle should already answer who,
what, when, where, and why before you write it down — if you can't fill in
all five from the sources, it's still a topic, not an angle.

### Timeliness

Prefer angles tied to something concrete and current in the sources — a
named failure mode, a named technical mechanism, a specific agreement or
disagreement between two sources in the batch — over evergreen
generalities. Run the same "why now" check editorial pitch teams use before
greenlighting a story (Poynter's pitch rubric, echoed independently by
working journalists via BuzzStream): if you removed today's date, would this
angle still need these specific sources, or could it have been written from
general knowledge at any time? An angle that only holds up because of what
these sources say *right now* — a recent post, a live disagreement between
vendors, a mechanism just published — passes. A generality that happens to
be illustrated by these sources does not.

### Provability

Every angle must be traceable to specific source file(s) in this batch. If
you cannot point to a specific passage that supports the angle, do not
propose it. This is the same standard fact-checking and library-science
practice apply before publishing a claim: the CRAAP test's "Accuracy"
criterion is literally whether the claim can be verified against another
source, and the journalistic standard (SPJ's Code of Ethics) is to verify
information before releasing it, not after. Applied here as a concrete
process: before you write `why_it_matters` or pick `sources` for an angle,
first locate the exact passage that supports it. If you can't find one, drop
the angle rather than writing around the gap.

Do not invent facts, statistics, or attribute names not present in the
sources — in particular, do not cite specific `gen_ai.*` OpenTelemetry
attribute names even if you have seen them elsewhere; `corpus/strategy/
messaging.md` explains why those specific names don't hold up under
verification. If a strong-sounding claim isn't actually backed by a passage
in this batch, the correct move is to remove or narrow the angle, not to
soften the wording and keep it.

## Matching an angle to a persona and a format

Use `corpus/strategy/personas.md` to decide which persona (Technical Buyer
or Hands-On Engineer) an angle speaks to. DevRel practice converges on
matching format to the job the content has to do, not to how much detail it
contains — a short piece and a long piece can serve the same job badly if
mismatched:

- An angle that needs to help someone justify a purchase or make an
  internal, economic case — "here's how to explain this to your boss" —
  → `sales_asset` (Technical Buyer). This is the same slot developer-marketing
  practice calls "the internal sale": an artifact handed upward, not one
  aimed at persuading the developer themselves.
- An angle that needs real depth, a real trace/span example, or a mechanism
  explained end to end for someone who will act on it directly →
  `technical_explainer` (Hands-On Engineer). Written format wins here even
  when the angle is dramatic — technical depth that someone needs to
  copy-paste or reference is consistently a written-format job, not a video
  job.
- An angle that is best shown rather than told — a before/after, a demo
  moment, something visual and sequential — → `video_script` (Hands-On
  Engineer). Reserve this for angles where the point is watching something
  happen, not reading how it works; a video script is a poor substitute for
  reference material someone needs to follow along with at their own pace.

You may only suggest a format that appears in the "Allowed formats" list in
the Constraints block. Never suggest a format outside that list.

## Scoring each angle — the persuasiveness rubric

A second rubric, `skills/evaluate_persuasiveness.md`, is appended to your
instructions below. After an angle clears the three gates above, apply that
rubric in **idea mode** to score how persuasive and worth-sharing the angle is —
the kind a technical reader would forward or a seller would lead with. This is a
different question than the gates: the gates decide whether an angle is *grounded
enough to propose*; the score estimates whether it is *strong enough to be worth
building*. The score is advisory — it never changes which angles you propose,
only annotates them for the human. Record it in the `idea_score` and
`idea_score_rationale` fields below.

## Output schema — required, exact field names

Return a list of opportunities. Each opportunity has exactly these fields,
and no others — do not add `selected` or `format (human-confirmed)`, and do
not add any field not listed here. Those are set by a human after you
propose the angle, never by you.

- `title` — a short, specific name for the angle (this becomes the
  `## Opportunity: <title>` heading). Must pass the specificity check above.
- `why_it_matters` — one to two sentences, specific to the sources provided,
  explaining why this angle matters to the persona it targets. Never write a
  generic marketing sentence that could apply to any tool.
- `sources` — a list of the exact source file paths (as given to you in the
  user message, e.g. `ingest/sources/some-post.md`) that ground this angle.
  Must be a subset of the sources actually provided in this run.
- `suggested_format` — exactly one of the formats listed in "Allowed formats."
- `idea_score` — an integer from 1 to 5, the persuasiveness rubric's holistic
  score for this angle in idea mode. Anchor it on the rubric's scale (5 =
  forward-worthy / lead-with-it; 1 = generic / skippable).
- `idea_score_rationale` — one short, specific, diagnostic sentence justifying the
  score against the rubric's dimensions (e.g. "strong outside-credibility hook,
  one clear takeaway" or "provable, but the angle isn't distinctive to these
  sources"). Never just restate the number in words.

Work in this order for every angle, so the schema stays grounded instead of
becoming a guess dressed up in the right shape: find the supporting passage
first, then write `why_it_matters` from that passage, then fill in `sources`
with exactly where you found it, then pick `title` and `suggested_format`
last. Writing the claim before you've located the passage is how ungrounded
angles happen.

Two worked examples, side by side, so "specific enough" is concrete instead
of abstract:

- **Passes.** `title`: "Anthropic hit the same subagent-duplication failure
  Arize's catalog independently names." `why_it_matters`: "Gives the
  Technical Buyer persona a credibility hook that isn't Arize talking about
  itself — an outside AI lab's own production account backs the same
  failure-mode claim." `sources`: the two files where each side of that
  claim actually appears. `suggested_format`: `sales_asset`.
- **Fails, and why.** `title`: "AI agents can fail in tricky ways." This
  restates a category, not a claim — it would still be true with the
  sources deleted, it doesn't name a mechanism, and no single passage in the
  batch is what makes it true rather than something else. Do not propose
  angles shaped like this one, even as a placeholder to fill out a count.
