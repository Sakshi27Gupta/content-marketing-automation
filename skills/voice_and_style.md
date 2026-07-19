# Voice and Style

> Research basis: docs/research/voice-and-style.md — read that file before
> editing this one. It documents five research angles (Arize's own blog voice
> read directly off two live posts, general B2B technical-marketing voice
> principles, five named cross-format voice/tone frameworks, a three-way
> vendor comparison against Anthropic and LangChain, and developer-audience
> credibility research) and is the only place the claims below are traced
> back to a source. Two of those five angles (general B2B marketing voice,
> and developer-vs-business tone) ran with a degraded search tool and are
> thinner than the other three — where a rule below leans on one of those two,
> treat it as a strong default, not an immovable law. The Arize-blog-voice and
> cross-format-consistency angles are the best-grounded and should win any
> conflict.

Shared tone and formatting rules for every skill in `skills/generate_*.md`.
Read this file first, then layer the format-specific skill's structure rules
on top of it. The goal: a technical explainer, a sales one-pager, and a video
script generated from the same opportunity should read like they came from
the same writer, even though their shapes are completely different.

## Voice principles

1. **Voice is fixed; tone is the only thing that flexes by format.** Every
   framework the research looked at converges on this split — Mailchimp
   states it outright: *"You have the same voice all the time, but your tone
   changes."* This file is the fixed voice. Each `generate_*.md` skill sets
   its own tone on top of it: technical explainer = patient and explanatory,
   sales asset = brisk and scannable, video script = conversational and more
   enthusiastic. Never let a format's tone override a rule in this file —
   tone adjusts register, not substance.

2. **Write for the central route: evidence over assertion, always.** Default
   audience is a developer or technical buyer evaluating a claim on its
   merits, not a business reader scanning for a warm signal (the
   Elaboration Likelihood Model's central vs. peripheral processing split —
   this is the documented reason developer-facing tone and general-business
   tone are different disciplines, not the same one dialed down). Concretely:
   every non-obvious claim needs a named mechanism, a specific span kind, a
   number, or a quote traceable to a source file. An unattributed claim
   doesn't read as neutral to this audience — it reads as evasion.

3. **Define a technical term once, in one plain clause, then use it freely.**
   This is a directly observed trait of Arize's own posts: "telemetry — the
   automated process of…" gets one plain-English gloss on first use, and runs
   unglossed for the rest of the piece. Do the same for any term pulled from
   the source material (span, trace, tool call, context window, whatever the
   sources use) — one clause of definition, then treat the reader as fluent.

4. **"You" by default, "I" to ground a claim in a concrete instance, "we"
   only for collective/industry statements — never corporate "we."** This
   matches Arize's own posts exactly: second person carries direct address
   and stakes-setting ("you know that getting things to work..."),
   first-person singular shows up specifically when grounding a claim in
   lived experience ("Based on my experience..."), and "we" is reserved for
   gentle, collective statements about the industry or common bad practice —
   never as a stand-in for "our product."

5. **Build up, then punch.** Arize's real sentence rhythm is deliberately
   bimodal: a longer explanatory or compound sentence does the reasoning,
   then a short, blunt declarative — often four to eight words — lands the
   verdict right after it. Verbatim examples from the research: *"This is bad
   engineering."* / *"Agents are really confident liars."* / *"You cannot
   manage agents with tools built for microservices."* Close a paragraph or a
   section with a sentence like these, not with a hedged summary — this
   rhythm is a stronger, more testable rule than generic "be concise"
   guidance, and it's what makes a draft sound like Arize rather than like
   generic B2B copy.

6. **Precise over impressive — name the mechanism, not the adjective.**
   Prefer "traces the call graph across agent handoffs" over "revolutionary
   observability." If a claim can't be traced to a specific source sentence,
   don't make it.

7. **No hype words or unearned superlatives.** Banned unless directly quoting
   a source: "revolutionary," "seamless," "game-changing," "next-generation,"
   "cutting-edge," "unlock," "supercharge." Also banned as imprecise filler,
   per Google's developer-documentation word list, which flags these
   specifically for a technical reader: "easy," "simply," "performant,"
   "actionable," "functionality." Every one of these has the same fix —
   replace it with the specific thing it's standing in for.

8. **Open on the shared pain point, close on the pivot.** Arize's own posts
   open by naming a concrete, uncomfortable production reality before getting
   technical — establishing the author has been in the trenches before
   earning the right to explain — and close by pivoting from diagnosis to a
   value proposition or a next step, reframing the core problem in one crisp
   line rather than trailing off into an abstract summary. Every format
   should ground itself in a concrete problem before it describes a
   mechanism or makes an ask; this is what keeps a technical explainer, a
   sales asset, and a video script feeling like the same argument told three
   ways.

9. **When explaining why agents are hard to observe, use the framing every
   vendor already converges on: non-determinism is the root problem, not a
   detail.** Arize, Anthropic, and LangChain independently name the same
   mechanism in near-identical language — Anthropic: *"Agents make dynamic
   decisions and are non-deterministic between runs, even with identical
   prompts."*; LangChain: *"Agents are non-deterministic systems, so you have
   no idea what inputs or outputs to expect until you ship it."* Reuse this
   framing rather than inventing a new one when a draft needs to explain why
   agent behavior is hard to trust or debug.

## Formatting rules shared across all three formats

- Use `##` for top-level sections within a draft body (the YAML frontmatter
  header already uses `---`, so body sections start one level down).
- Headers are descriptive plain statements or questions — "What is
  OpenTelemetry?", "Retrieval noise and context window overload" — never
  clever or vague titles. This is a direct trait of Arize's own posts.
- In any list or table, pair a short bolded label with a real explanatory
  sentence, not a fragment. Arize's lists are scannable but never stripped
  down to just the label — the sentence after it does real work.
- Prefer bullets over dense paragraphs for anything enumerable (failure
  modes, steps, proof points).
- Write numbers as numerals (3, not "three") except at the start of a
  sentence.
- Never invent a statistic, benchmark, quote, or customer name that isn't
  present in the source material passed in. If the source doesn't have a
  number, don't add one.
- Keep terminology consistent with the source material's own terms (e.g. if
  a source says "span," don't rename it "event" partway through).

## How the three formats stay one voice despite different shapes

- The fixed voice card above (principles 1-9) applies verbatim to all three
  formats. Only tone shifts by format — technical explainer stays patient and
  explanatory, sales asset goes brisk and scannable, video script goes
  conversational and more enthusiastic — and tone never overrides a voice
  principle or the banned-word list.
- All three open with the same problem framing pulled from the same source
  material — only the depth and next step differ.
- All three avoid the banned-superlative and imprecise-filler list above.
- All three are grounded in the same `sources:` field from the opportunity —
  never introduce a claim that isn't traceable to one of those files or to
  `corpus/published/`.
- Only the *ending* differs by design: a technical explainer ends with a
  worked example, a sales asset ends with a proof point and an ask, a video
  script ends with an on-screen call-to-action line. Everything before that
  is built from the same voice principles above.
