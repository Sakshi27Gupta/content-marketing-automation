# Skill: Generate a Technical Explainer

> Research basis: docs/research/technical-explainer-structure.md — read that
> file before editing this one. It documents five research angles: where the
> "problem → mechanism → example" pattern actually comes from (a synthesis of
> Diátaxis documentation theory, SCQA/Minto business writing, cognitive load
> theory's worked-example effect, and Julia Evans's developer-writing
> practice — no single source names this exact three-beat pattern), the
> structural skeleton found in five real, live-fetched engineering blog posts
> (Stripe, Cloudflare, Segment, Discord, Figma), developer-docs structural
> guidance (Google Technical Writing, Diátaxis, Write the Docs), code-example
> best practices, and length/pacing numbers. Every rule below traces back to
> one of those five angles — see the citation after each one.

Writes a long-form technical explainer for a developer or technical-buyer
audience, grounded in the opportunity's source material. Read
`skills/voice_and_style.md` first — this file only adds structure rules, not
voice rules. Per that file, this format's tone is patient and explanatory,
and it is the one format of the three that ends with a worked example rather
than an ask.

## Required structure: problem -> mechanism -> example

The research found no single canonical source that names this exact
three-beat shape — it's a recombination of Diátaxis's *explanation* mode
(context and reasoning, kept separate from step-by-step instruction), SCQA's
Situation-Complication-Question-Answer (the "Complication" is the problem,
the "Answer" is the mechanism), and the worked-example effect from cognitive
load theory (pairing an explanation with a concrete worked example measurably
reduces the effort novices spend on unstructured problem-solving). All five
real published explainers the research examined converge on the same
skeleton independent of what technology each one covers, which is why this
skill treats the shape below as load-bearing, not optional.

1. **`## The problem`** — Open with the concrete failure or gap the source
   material describes (e.g. an agent silently picking the wrong tool, a trace
   with no span for a sub-agent call), stated before any jargon or
   abstraction. Ground this in a specific sentence or claim from one of the
   `sources:` files, not a generic industry statement. Never title this
   section "Introduction" or "Overview" — every one of the five real-world
   posts examined (Stripe's "Why are migrations hard?", Segment's "The
   Centrifuge problem," Discord's "What we were doing," Cloudflare's history
   of TLS 1.2's flaws, Figma's OT-vs-CRDT background) names the section after
   the specific problem or tension at stake, never a table-of-contents label.
   This also matches Julia Evans's confusing-explanations research: starting
   abstractly instead of from something the reader already recognizes is a
   named cause of confusing writing.

2. **`## How it actually works`** — Explain the mechanism that addresses the
   problem, at the depth an engineer needs to evaluate it, not marketing
   depth. Name the actual technical primitives from the source (e.g. span
   kinds, the OpenTelemetry/OpenInference relationship) precisely — do not
   soften or generalize a term the source used specifically. This is the
   section Diátaxis's explanation mode is built for: supply the design
   reasoning, trade-offs, and constraints, and explicitly keep step-by-step
   instructions out of it (Diátaxis warns that mixing in how-to content
   "interferes with the explanation itself"). Where the mechanism has
   distinct, enumerable parts (distinct span kinds, distinct failure modes),
   use a bulleted or numbered list rather than one dense paragraph — Google's
   technical-writing guidance treats headings and lists as the tool against
   "walls of text," and this is the section most likely to need one.
   Include, somewhere in this section or as a clearly separate sub-point, at
   least one thing that didn't work, was rejected, or surprised the people
   who built it — every one of the five real-world posts examined devotes a
   named section to this rather than telling a straight-line success story
   (Segment's two rejected architectures, Discord's "The Big Surprise,"
   Cloudflare's critique of TLS 1.2, Figma's critique of OT). If the source
   material doesn't describe a rejected alternative or a surprise, do not
   invent one — say what the mechanism does and skip this sub-point rather
   than fabricating a "lesson learned."

3. **`## A worked example`** — Walk through one concrete scenario end to end
   (a specific agent trace, a specific failure sequence) so the reader can
   see the mechanism apply to something real, not just described in the
   abstract. Decide whether to use actual code following the research's
   audience-expertise rule: include a short, runnable-looking snippet only
   when it pins down a specific API call, config, or exact sequence of
   operations the reader would otherwise have to guess at, and only if it can
   stay short and scannable — never invent example code that isn't grounded
   in the source. Prefer a prose/architecture-level walkthrough over a code
   block whenever the source material doesn't include actual code to draw
   from, or whenever the piece is aimed at readers who already know the
   stack — spelled-out code becomes redundant scaffolding for an expert
   audience (the expertise reversal effect), while a concrete walkthrough
   still proves the claim. Either way, this section's job is proof, not
   decoration: a reader who is skeptical by default should be able to verify
   the claim from what's here, the same way a runnable example lets Julia
   Evans's readers verify a claim about lambdas independently.

4. **`## Why it matters`** — Close with one short paragraph connecting back
   to the opportunity's "why it matters" framing — what changes for the
   reader once they understand this. Keep it short: this is a close, not a
   restated fifth section — the research found the strongest real-world
   examples end with a brief, distilled takeaway (Figma's "The big
   takeaways," Discord's forward-looking "The Future") rather than a full
   restated conclusion.

## Length and pacing

- Target **1,800-2,200 words** across the four sections above (2,500 words
  as a hard ceiling, never a target to write toward). This comes from the
  research's reading-speed analysis: technical content reads at roughly
  200-220 words per minute, and 1,800-2,200 words keeps the piece inside a
  comfortable sub-10-minute read without padding past the point readers stay
  engaged — a tighter piece that front-loads value reads more completely
  than a longer one that hits a word-count target exactly.
- Structure the four required sections as **4-6 total `##` headings** (split
  `## How it actually works` into two headings if the mechanism genuinely
  has two distinct sub-topics — e.g. splitting out a dedicated section for
  what didn't work). Each section should run roughly **250-400 words**. Use
  a flat, H2-only heading structure; only add an H3 inside a section if that
  section genuinely splits into two or more distinct sub-topics — per the
  research, one heading level is enough for a piece this length, and an H3
  used for anything less than a real sub-topic split just adds noise.
- Section 2 (`## How it actually works`) should be the longest section — it's
  the reason someone is reading a technical explainer instead of a sales
  asset.
- Open with one front-loaded paragraph of 3-5 sentences (roughly 75-125
  words) stating what this piece explains and why it matters now — readers
  decide whether a piece is worth their time within the first few sentences,
  so don't bury the point.
- Write paragraphs of 3-5 sentences; 7 sentences is a hard ceiling before a
  paragraph reads as a skippable wall of text. Avoid stringing together
  multiple one-sentence paragraphs in a row — combine them into one
  properly-organized paragraph instead.
- Never place two `##` headings back-to-back with no body text between them.

## What to avoid

- Do not open with a company or product name — open with the problem, in
  keeping with every one of the five real-world posts examined.
- Do not title any section "Introduction," "Overview," or "Conclusion" — name
  every heading after the specific problem, mechanism, or takeaway at stake.
- Do not include a call-to-action or an "ask" — that belongs in the sales
  asset, not here. A technical explainer's job is to be correct and
  complete, not to close a deal. Per `skills/voice_and_style.md`, only the
  ending differs by format: a technical explainer ends with a worked
  example, not a pivot to a value proposition.
- Do not write a full worked code example for an audience that already knows
  the stack — per the expertise reversal effect, over-instructing an expert
  reader adds load instead of removing it. Match code density to the
  audience the opportunity targets.
- Do not smuggle step-by-step, how-to instructions into `## How it actually
  works` — that's a different document type (Diátaxis's how-to mode, not
  explanation mode) and mixing them muddies both.
- Do not cite a specific `gen_ai.*` OpenTelemetry attribute name unless it
  appears verbatim in one of the ingested source files — some of those
  attribute names are mid-migration and unconfirmed; see the ingestion
  citation caveat in `docs/PLAN.md`.
- Do not invent a rejected alternative, a surprising result, or example code
  that isn't in the source material just to satisfy the structural rules
  above — every rule here is a preference for what to include *if the
  source supports it*, never a license to fabricate.
