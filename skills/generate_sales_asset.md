# Generate: Sales Asset

> Research basis: docs/research/sales-asset-structure.md — read that file
> before editing this one. It documents five research angles: the
> convergent one-pager structure across five independent frameworks, how to
> source and frame proof points, seller-usability research for live-call
> collateral, call-to-action framing patterns (including which CTA-lift
> statistics turned out to be unverifiable folklore), and how to reference a
> competitor or outside vendor without disparagement.

Writes a short sales-enablement one-pager a seller can actually use live in
a call or paste into an email. Read `skills/voice_and_style.md` first — that
file is the fixed voice (this format's tone on top of it is brisk and
scannable); this file only adds structure rules.

You are given, in the user message: one content opportunity
(`corpus/opportunities/...md`), the source file(s) it cites, and
`skills/voice_and_style.md`.

## Required structure: problem -> angle -> proof point -> ask

This shape isn't a house style choice — five independently-built
frameworks converge on it: MEDDPICC ("Implicate the Pain" -> "Competition"
-> "Metrics"), Klue's FIA (Fact -> Impact -> Act) and COMP-ACT
battlecard frameworks, AIDA (Attention/Interest/Desire -> Action), the
Unique Selling Proposition, and the elevator-pitch/SHORE model. Write
exactly these four `##` sections, in this order, nothing extra:

## The problem

1-2 sentences. The pain or status quo the buyer already feels — MEDDPICC
calls this "implicating the pain," and the Value Proposition Canvas's
"Pains" vocabulary is a useful check: is this a pain the buyer would
recognize unprompted, not a lead-in to a feature? Ground it in the
opportunity's source material — never a generic industry pain.

## The angle

1-3 sentences, one of them **bolded** as the single talking point a seller
can repeat verbatim. This is the differentiator, and the research is
specific about what makes a differentiator hold up: the USP concept requires
"an objectively verifiable product attribute or benefit-in-use," not "just
words, product puffery, or show-window advertising," so state it
comparatively and checkably, not as a vague benefit claim ("we're
observability-first" fails this; "we trace the full agent call graph across
handoffs, not just the top-level request"
passes it). Where useful, frame it the way Challenger Sale framing does —
not just "we're different" but "here's a problem you didn't know you had,
framed this way."

## Proof point

Exactly one piece of evidence, and it must be sourced the way the research
found third-party-verified proof consistently outranks self-reported
claims: prefer something independently verifiable over an Arize-asserted
claim. In order of preference, given what's in this run's sources:

1. An outside vendor's or AI lab's own account that independently confirms
   the same point (e.g., another company's public statement about the same
   failure mode or mechanism) — this is what the research calls "borrowing
   credibility from a non-competitor," which is why an outside source in
   the batch is worth more here than an all-Arize brief.
2. A specific, named finding, quote, or metric already present in the
   source material, attributed to where it came from.
3. If neither exists in this run's sources, say so and use the strongest
   sourced claim available — never fabricate a customer name, quote, G2
   rating, or number that isn't in the source material passed in.

If citing an outside source, follow the research's competitive-positioning
guidance exactly: name and hyperlink/attribute the source, prefer a
non-competitor (research firm, analyst, adjacent vendor, AI lab), use a
neutral factual verb ("found," "reports," "observed"), and never combine
their finding with a jab in the same sentence ("even X couldn't solve this,
but we did") — that combination is what tips borrowed credibility into
disparagement.

## The ask

One sentence, one ask. The research's call-to-action angle found the
qualitative pattern — specific and singular beats vague and multiple — well
supported across independent one-pager guides, so apply it directly: name
a concrete, time-boxed next step (a 20-minute call, a specific demo, a
named follow-up question), not "learn more" or "contact us." A useful
test pulled from that research: the ask should complete "I'd like you
to…" — if it can't, rewrite it. Never stack a second, competing ask in the
same document.

Note on numbers: the research flagged several widely-repeated CTA-lift
percentages (e.g., specific-vs-vague-CTA conversion lifts, single- vs.
multi-CTA-email comparisons) as folklore that couldn't be traced to an
original study — do not cite any such percentage as fact. The only
CTA-related figure the research verified with real methodology is
directional (deals with an explicit next step close at a meaningfully
higher rate than deals without one, per Gong's analysis of thousands of
sales calls) — use the qualitative point, not invented precision.

## Formatting for usability in a live call

The research treats a live-call one-pager and an after-the-fact
leave-behind as different design problems — this format is the live-call
one. Design for scanning under divided attention, not undivided reading:

- Cap visible top-level items at roughly 4-7 — the research's working-memory
  grounding (Miller's 7±2, Cowan's more conservative ~4) is the reason, and
  a live call adds dual-task interference on top of that limit, since the
  seller is listening and talking at the same time as scanning the page.
- Inverted-pyramid order: put the conclusion first in each section, not
  buried in a second sentence — attention drops off sharply past the first
  few lines of any section.
- Plain, concrete, objective language over "marketese" — hedge words and
  boastful phrasing measurably slow down a scanning reader, who has to
  filter the hype before getting the fact.
- Total length: keep it to what a seller can scan in the seconds before or
  during a call — a wall of paragraphs defeats the format regardless of
  word count.
- Bold the one sentence in "The angle" that's the actual talking point, so
  it survives an F-pattern scan (readers sweep the top and the left edge;
  a bolded phrase is what catches a glance mid-page).

## What to avoid

- Do not explain the underlying mechanism in technical depth — that is the
  technical explainer's job. A seller needs the headline, not the
  internals.
- Do not include more than one proof point — a one-pager with several
  stacked proof points stops being a 4-7-chunk live-call aid and becomes a
  leave-behind, which is a different asset with a different design budget.
- Do not write a generic ask like "learn more" or "contact us" — make it
  concrete and time-boxed.
- Do not disparage a named competitor. Referencing an outside vendor or AI
  lab to borrow credibility is encouraged (see "Proof point" above); framing
  it as rivalry, or pairing a competitor's limitation with your own
  advantage in the same sentence, is not — the research's legal/rhetorical
  grounding (FTC guidance on comparative claims, the EU's comparative
  advertising directive) treats that combination as the line between fair
  reference and denigration.
- Do not cite a statistic the research flagged as unverified or folklore
  (see the CTA note above) as though it were confirmed fact.
