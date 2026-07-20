# Research: Persuasiveness and Shareworthiness

Grounds `skills/evaluate_persuasiveness.md` — the rubric that scores whether a
content idea (Module 2) or a finished draft (Module 3) is not just *correct* but
*persuasive and worth sharing* with a technical GTM audience.

**Method note — this is a synthesis, not a fresh research pass.** Every claim
below is drawn from research already run, verified, and quote-checked in this
repo's other research documents. That is deliberate, and it follows the
persistent-corpus principle in `CLAUDE.md`: "Do not re-derive synthesis on every
run. Compile once, then keep it current." Re-running a live web fan-out would
mostly re-derive material already sitting in `docs/research/`. So this document
recombines the persuasion-relevant findings that are scattered across five
existing research docs into one evaluation rubric, and cites the specific source
doc for each. Where a specific statistic or quote appears below, it is attributed
to the repo research doc that fetched and verified it against the live source —
not re-quoted from memory. If a future editor wants to harden a specific claim,
the trail leads back through the cited doc to the original URL.

The evaluation rubric is built from five dimensions. Each is something a strong
technical marketing piece does and a forgettable one skips.

---

## Dimension 1 — Hook: opens on a concrete, specific stake

The single best-evidenced finding across the corpus is that a described failure
or concrete stake earns attention where a capability claim does not.

- `docs/research/content-opportunity-rubric.md` converges on this from *Made to
  Stick* (Heath Brothers), the Stanford story-vs-statistic study, and
  developer-specific evidence (Buttondown's note on why Stripe's migration
  postmortem outlasted its feature docs; the pattern of GitLab/Cloudflare/Vercel
  incident writeups outperforming marketing copy for technical trust). A named
  failure with a named cause is what earns attention.
- `docs/research/video-script-structure.md` (demo-video-structure angle) found
  ~14 independent sources agree the opening should be the buyer's problem or a
  quantified cost — **explicitly not** the company name, logo, or a feature list —
  and that a viewer decides within roughly the first eight seconds whether the
  content is worth their attention.
- `docs/research/sales-asset-structure.md` grounds the same move in sales
  methodology: MEDDPICC's "Implicate the Pain" and the Challenger Sale's reframed,
  teaching-first view of the buyer's problem.
- `skills/voice_and_style.md` principle 8 ("open on the shared pain point, close
  on the pivot") already encodes this for generation; the rubric checks whether it
  actually happened.

**What the judge looks for:** does the piece (or the angle's title/`why it
matters`) open on a specific, recognizable pain, failure, or stake pulled from the
source material — not a category label or an abstract benefit?

## Dimension 2 — Single takeaway: one memorable, repeatable point

Persuasive pieces make one point land, not five points blur.

- `docs/research/sales-asset-structure.md`: the Unique Selling Proposition
  requires "an objectively verifiable product attribute or benefit-in-use," i.e.
  one differentiator stated checkably; the call-to-action angle found across
  independent one-pager guides that a single, specific ask beats a vague or
  multiple ask (Gong's analysis of 8,382 deals: deals with a discussed next step
  closed at 20% vs 5% without).
- `skills/identify_opportunities.md`'s "replace the category with the name" test
  (drawn from the same rubric doc's hook angle) is the idea-level version: a title
  that only works as a category label is not an angle yet.
- `docs/research/video-script-structure.md`'s "Rule of Three" — show 2-3 things
  exceptionally well rather than a full feature tour — is the same discipline
  applied to a demo.
- `skills/voice_and_style.md` principle 5 ("build up, then punch") is the
  sentence-level tell: a piece with a single takeaway can land it in one blunt
  declarative; a piece without one trails off into a hedged summary.

**What the judge looks for:** is there one clear thing a reader would repeat,
quote, or forward — or does the piece hedge across several competing points?

## Dimension 3 — Proof and credibility: the central claim is backed, not asserted

- `docs/research/sales-asset-structure.md`'s proof-point-sourcing angle documents
  a hierarchy of evidentiary weight: independently-verifiable evidence
  (third-party review platforms, analyst reports, named customer quotes with hard
  metrics, an outside AI lab's own account) outranks anything the vendor asserts
  about itself. Peer/independent voice is cited as trusted far more than vendor
  description. Cialdini's Authority principle is the standard name for borrowing
  credibility from a respected outside party.
- The competitive-positioning angle in the same doc shows the mechanics: name the
  outside source, attribute it with a neutral factual verb ("found," "reports"),
  and never pair it with a disparaging jab.
- `skills/voice_and_style.md` principle 2 ("evidence over assertion, always") and
  `skills/identify_opportunities.md`'s provability gate both demand every
  non-obvious claim trace to a specific passage. An unattributed claim doesn't
  read as neutral to a technical audience — it reads as evasion.

**What the judge looks for:** is the load-bearing claim backed by specific,
checkable evidence — ideally an outside/third-party source in the batch — rather
than vendor assertion or a vague superlative? For an all-Arize source set, is the
strongest available sourced claim used, without inventing a number or quote?

## Dimension 4 — Audience usefulness: gives the reader something to do

A piece "worth sharing" hands its reader something usable — a technical reader
something to try or reference, a seller something to say or send.

- `corpus/strategy/personas.md` (built from
  `docs/research/technical-audience-personas.md`) splits the audience into the
  Technical Buyer (needs to make an internal, economic case) and the Hands-On
  Engineer (will act on the content directly). DevRel practice in
  `skills/identify_opportunities.md` frames the buyer artifact as "the internal
  sale" and the engineer artifact as reference/depth.
- `docs/research/sales-asset-structure.md`'s CTA angle: the ask should be a
  concrete, time-boxed next step ("Book a 20-minute pipeline review"), passing the
  "I'd like you to…" test, not "learn more."
- `docs/research/video-script-structure.md`: the CTA is one specific, low-friction
  next step matched to funnel stage.

**What the judge looks for:** does the piece give its specific target persona
something they can act on, hand upward, say on a call, or reference at their own
pace — or is it generically informative with no usable next move?

## Dimension 5 — Distinctiveness and shareworthiness: would anyone actually pass it on?

- `skills/identify_opportunities.md`'s specificity gate: keep an angle that only
  makes sense because of what is actually in *these* sources; reject one that
  would be equally true with the sources deleted or written about any competitor.
- `docs/research/sales-asset-structure.md` (seller-usability angle) cites NN/g's
  finding that objective, concise copy scored 124% better on usability than
  "marketese" (boastful, hedge-word-laden copy), because readers must filter hype
  before extracting the fact. Plain and concrete travels; promotional does not.
- `docs/research/content-opportunity-rubric.md`'s developer-trust evidence
  (incident writeups outperforming marketing copy) is the shareworthiness signal
  in the wild: technical readers forward the credible and specific, not the
  polished and generic.
- *Made to Stick*'s "Unexpected" and "Concrete" (via the same rubric doc) are the
  memorability mechanics underneath.

**What the judge looks for:** would a technical reader actually forward this, or a
seller actually lead with it — because the angle is distinctive and only-true-of
-these-sources — versus generic content they would skim and ignore?

---

## Scoring scale (1-5)

The judge returns one holistic 1-5 score per artifact plus a one-line summary.
The five dimensions above are the lenses, not five separate sub-scores — a piece
strong on proof but with no distinctive angle is not a 5.

- **5 — Forward-worthy / lead-with-it.** Concrete hook, one sharp takeaway, a
  verifiable (ideally outside) proof point, a clear use for the target persona,
  and an angle only these sources make possible. A technical reader would send it
  to a colleague; a seller would open a call with it.
- **4 — Strong.** Clearly persuasive and grounded, with one dimension a notch shy
  (e.g. the takeaway is right but slightly buried, or the proof is solid but
  vendor-sourced where an outside source was available).
- **3 — Solid but not distinctive.** Correct, on-voice, adequately grounded, but
  the angle could have been written about any comparable tool, or the takeaway is
  diffuse. Useful, not memorable.
- **2 — Weak.** A real gap in at least one dimension — a soft hook, an
  unsupported central claim, no usable next move, or hype standing in for
  specifics.
- **1 — Generic / skippable.** Category-level claims, assertion without proof, no
  distinctive angle. A reader would neither act on it nor pass it on.

## Two modes: idea vs. draft

The same five dimensions apply at both stages, only the evidence differs.

- **Idea mode (Module 2).** The judge sees a proposed angle — its title,
  `why it matters`, and cited sources — before any content exists. It scores the
  *potential*: is the hook concrete, the takeaway singular, the claim provable
  from the cited passages, the audience fit clear, and the angle distinctive? This
  is the `idea score` written into each opportunity.
- **Draft mode (Module 3).** The judge sees the finished draft and scores what was
  actually delivered against the same five lenses. This is the `persuasiveness`
  score in the draft header, run alongside — and independently of — the
  voice-and-style judge.

## Summary for skills/evaluate_persuasiveness.md

- Score one holistic 1-5 plus a one-line summary; the five dimensions (hook,
  single takeaway, proof/credibility, audience usefulness, distinctiveness) are
  lenses, not additive sub-scores.
- Anchor the scale on behavior: a 5 is forward-worthy/lead-with-it; a 1 is
  generic/skippable.
- Never reward fabrication — a persuasive-sounding but unsourced claim scores
  *lower* on Dimension 3, not higher. The rubric shares the corpus-wide rule: if a
  number, quote, or customer name is not in the source material, its absence is
  not a license to invent one.
- Keep the summary specific and diagnostic ("takeaway is buried under setup"),
  not a grade restated in words ("pretty good").
- Apply the same five lenses in idea mode (potential, from the angle) and draft
  mode (delivery, from the finished piece).
