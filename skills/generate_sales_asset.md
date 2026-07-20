# Generate: Sales Asset

> Research basis: docs/research/sales-asset-structure.md — read that file before
> editing this one. It documents five research angles: the convergent one-pager
> structure across five independent frameworks (MEDDPICC, Klue's FIA/COMP-ACT,
> AIDA, USP, elevator-pitch/SHORE), how to source and frame proof points, the
> live-call-card vs. leave-behind distinction, call-to-action framing patterns
> (including which CTA-lift statistics turned out to be unverifiable folklore),
> and how to reference a competitor or outside vendor without disparagement.

Writes a **full sales-enablement one-pager** a member of the sales team can
actually work from — the kind of leave-behind a rep who never heard the call can
still pick up and use. Read `skills/voice_and_style.md` first — that file is the
fixed voice (this format's tone on top of it is brisk and scannable); this file
only adds structure rules.

You are given, in the user message: one content opportunity
(`corpus/opportunities/...md`), the source file(s) it cites, and
`skills/voice_and_style.md`.

## This is a leave-behind, not a glance-and-go card

The research draws a sharp line between two sales documents. A **live-call card**
is scanned under divided attention while the rep is talking — capped at 4-7
visible chunks, one proof point, nothing to read start-to-finish. A
**leave-behind one-pager** is read with undivided attention, often later,
sometimes by someone who never heard the call — so it can carry more density: a
fuller argument, more than one proof point, a talk track, discovery questions, and
pre-answered objections (per the seller-usability angle's live-vs-leave-behind
table). **This skill writes the leave-behind.** The earlier version of this format
produced a five-line stub that a rep could not actually run a conversation from;
the point of this rewrite is a document with enough substance to be useful, while
still staying scannable (bold labels, one idea per line, conclusion-first).

Aim for roughly a single page — about 400-700 words. Long enough to be genuinely
useful, short enough that it never becomes a deck.

## Required structure: a sales-enablement one-pager

Write exactly these nine `##` sections, in this order. Every section is required
except `## Objection handling`, which is written only when the source material
genuinely supports an objection/response pair (see that section).

## Headline

One sentence: the positioning line, stated as a Unique Selling Proposition — an
"objectively verifiable product attribute or benefit-in-use," not "just words,
product puffery, or show-window advertising" (USP). This is the one line the rep
would lead with. Make it comparative and checkable ("traces the full agent call
graph across handoffs, not just the top-level request"), never a vague benefit
claim ("observability-first").

## Who it's for

One or two lines naming the target persona from `corpus/strategy/personas.md`
(Technical Buyer or Hands-On Engineer) and the trigger — the compelling event or
situation that makes this relevant right now (MEDDPICC's "Compelling Event"). This
tells the rep *when to reach for this page*.

## The problem

2-3 sentences. The pain or status quo the buyer already feels — MEDDPICC's
"Implicate the Pain," checked against the Value Proposition Canvas's "Pains"
vocabulary: is this a pain the buyer would recognize unprompted, not a lead-in to
a feature? Ground it in the opportunity's source material, never a generic
industry pain. Where it fits, frame it the Challenger Sale way: not just a pain
they have, but one reframed so they see it differently.

## The angle

2-4 sentences, one of them **bolded** as the single talking point a seller can
repeat verbatim. This is the differentiator. State it comparatively and verifiably
(USP; Klue's COMP-ACT "a clear, concise statement comparing your offer to your
competitor's"), not as a vague benefit. This is the argument the rest of the page
supports.

## Proof points

One to three pieces of evidence — a leave-behind can carry more than the single
proof point a live card allows. Order them by evidentiary weight, following the
research's hierarchy (independently-verifiable evidence outranks vendor
self-report):

1. An outside vendor's or AI lab's own account that independently confirms the
   same point — "borrowing credibility from a non-competitor." An outside source
   in the batch is worth more here than an all-Arize brief.
2. A specific, named finding, quote, or metric already present in the source
   material, attributed to where it came from.
3. If neither exists in this run's sources, say so plainly and use the strongest
   sourced claim available.

Never fabricate a customer name, quote, G2 rating, or number that isn't in the
source material. If citing an outside source, name and attribute it, prefer a
non-competitor (research firm, analyst, adjacent vendor, AI lab), use a neutral
factual verb ("found," "reports," "observed"), and never combine their finding
with a jab in the same sentence ("even X couldn't solve this, but we did") — that
combination is what tips borrowed credibility into disparagement.

## Talk track

2-4 sentences written the way a rep would actually say them out loud, or paste
into an email — plain, first-or-second person, conversational. This is Klue's ACT
"talk tracks": the connective tissue that turns the angle and proof into something
a seller can deliver in the moment, not just facts on a page. It should sound like
a person talking, not like marketing copy read aloud.

## Discovery questions

2-3 open questions the rep can ask to surface the pain and qualify the prospect,
per Klue's ACT ("questions to ask") and SPIN-style discovery. Each should invite
the buyer to describe their own version of the problem this page addresses — not a
yes/no, and not a leading pitch disguised as a question.

## Objection handling

1-2 of the likeliest objections, each paired with an approved response — Highspot's
adjacent objection→rebuttal pairs, and Klue's "Show" principle that "talk tracks
supported by verifiable information help establish confidence and credibility."
Write only objections the source material actually equips you to answer with a
real, grounded response. **If the sources don't support a genuine objection/response
pair, write this section as a single line saying no well-grounded objection
surfaced from these sources, rather than inventing a straw-man objection or an
unsupported rebuttal.**

## The ask

One sentence, one ask. Name a concrete, time-boxed next step (a 20-minute call, a
specific demo, a named follow-up), not "learn more" or "contact us." The test: the
ask should complete "I'd like you to…" — if it can't, rewrite it. Never stack a
second competing ask in the same document.

Note on numbers: the research flagged several widely-repeated CTA-lift percentages
(specific-vs-vague, single- vs. multi-CTA) as folklore that couldn't be traced to
an original study — do not cite any such percentage as fact. The only verified
CTA figure is directional (deals with an explicit next step close at a
meaningfully higher rate than those without, per Gong's analysis of thousands of
calls) — use the qualitative point, not invented precision.

## Formatting for a scannable one-pager

Even as a leave-behind, this is read by busy people who scan before they read:

- Put the conclusion first in each section (inverted pyramid) — attention drops
  off sharply past the first line of any section.
- Pair a short bolded label with a real explanatory sentence in any list; bold the
  single talking point in "The angle" so it survives an F-pattern scan.
- Prefer plain, concrete, objective language over "marketese" — hedge-laden,
  boastful copy measurably slows a scanning reader.
- Keep the whole thing to roughly one page; a wall of paragraphs defeats the
  format regardless of word count.

## What to avoid

- Do not shrink this back into a 4-line stub — the whole point of this format is a
  one-pager a rep can actually work a conversation from.
- Do not explain the underlying mechanism in technical depth — that is the
  technical explainer's job. A seller needs the headline and the talk track, not
  the internals.
- Do not stack multiple similarly-weighted asks; keep "The ask" singular.
- Do not disparage a named competitor. Referencing an outside vendor or AI lab to
  borrow credibility is encouraged (see "Proof points"); framing it as rivalry, or
  pairing a competitor's limitation with your own advantage in the same sentence,
  is not.
- Do not invent an objection, a customer, a metric, or a CTA-lift statistic that
  isn't grounded in the source material — every section is a preference for what to
  include *if the source supports it*, never a license to fabricate.
