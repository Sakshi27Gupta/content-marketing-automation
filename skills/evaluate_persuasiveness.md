# Skill: Evaluate Persuasiveness and Shareworthiness

> Research basis: `docs/research/persuasiveness-and-shareworthiness.md` — read
> that file before editing this one. It traces each of the five dimensions below
> back to the specific existing research documents that verified them (the content
> opportunity rubric, the sales-asset and video-script structure research, the
> voice-and-style research, and the persona research). This rubric is a synthesis
> of that corpus, not a new research pass.

This is the shared judgement rubric for whether a piece of content is not just
*correct* but *persuasive and worth sharing* with a technical GTM audience — the
kind of thing a technical reader would forward to a colleague, or a seller would
open a call with. It runs in two places, in two modes:

- **Idea mode** — scoring a proposed content angle at the opportunity stage
  (Module 2), before any content exists.
- **Draft mode** — scoring a finished draft at the generation stage (Module 3),
  independently of and in parallel with the voice-and-style judge.

The five dimensions are the same in both modes; only the evidence you are looking
at differs. They are **lenses, not additive sub-scores** — you return one holistic
1-5 score, not an average of five.

## The five dimensions

1. **Hook — opens on a concrete, specific stake.** Does it open on a specific,
   recognizable pain, failure, or stake drawn from the source material — not a
   category label ("observability matters") or an abstract benefit? A described
   failure with a named cause earns attention; a capability claim does not.

2. **Single takeaway — one memorable, repeatable point.** Is there one clear thing
   a reader would repeat, quote, or forward? A piece that hedges across several
   competing points has no takeaway. The "replace the category with the name" test
   applies: if the main point would still be true with these specific sources
   deleted, it is a topic, not a takeaway.

3. **Proof and credibility — the central claim is backed, not asserted.** Is the
   load-bearing claim supported by specific, checkable evidence — ideally an
   outside/third-party source in the batch (another AI lab's own account, an
   analyst finding, a named metric) — rather than vendor assertion or a vague
   superlative? Borrowed outside credibility outranks self-report. Crucially, a
   persuasive-*sounding* but unsourced claim scores this dimension **lower**, not
   higher — fabrication is the opposite of proof.

4. **Audience usefulness — gives the reader something to do.** Does it hand its
   specific target persona something usable — a Hands-On Engineer something to try
   or reference, a Technical Buyer something to hand upward as an internal case, a
   seller something to say on a call or a concrete next step to ask for? Generic
   information with no usable next move fails this dimension.

5. **Distinctiveness and shareworthiness — would anyone actually pass it on?** Is
   the angle distinctive and only-true-of-these-sources, so a technical reader
   would forward it or a seller would lead with it — versus polished but generic
   content they would skim and ignore? Plain, concrete specifics travel; hype and
   "marketese" do not.

## The 1-5 scale

Return one holistic score. Anchor it on behavior, not on how many dimensions
"passed":

- **5 — Forward-worthy / lead-with-it.** Concrete hook, one sharp takeaway, a
  verifiable (ideally outside) proof point, a clear use for the target persona, and
  an angle only these sources make possible.
- **4 — Strong.** Clearly persuasive and grounded, with one dimension a notch shy
  (e.g. the takeaway is right but slightly buried, or the proof is solid but
  vendor-sourced where an outside source was available).
- **3 — Solid but not distinctive.** Correct and adequately grounded, but the angle
  could have been written about any comparable tool, or the takeaway is diffuse.
  Useful, not memorable.
- **2 — Weak.** A real gap in at least one dimension — a soft hook, an unsupported
  central claim, no usable next move, or hype standing in for specifics.
- **1 — Generic / skippable.** Category-level claims, assertion without proof, no
  distinctive angle. A reader would neither act on it nor pass it on.

A piece strong on one dimension but empty on another is not a 5. Proof without a
distinctive angle caps around 3; a great hook with an unsupported claim caps
around 2.

## The one-line summary

Always pair the score with a single specific, diagnostic sentence — name the
strongest or weakest dimension concretely ("takeaway is buried under three
sentences of setup"; "leans on an Arize-asserted claim where the LangChain source
would have been stronger proof"). Never restate the number in words ("pretty
good," "solid piece"). The summary is what makes the score actionable for the
human reviewer.

## Mode-specific guidance

### Idea mode (Module 2 — scoring a proposed angle)

You are scoring *potential* from the angle alone: its title, its `why it matters`
line, and the passages in the cited sources. Ask, of the angle: is the hook
concrete, the takeaway singular, the claim provable from the cited passages, the
audience fit clear, and the angle distinctive to these sources? This score is
advisory — it helps the human decide what to build, and never drops or reorders an
angle. Return the score and a one-line rationale for each opportunity.

### Draft mode (Module 3 — scoring a finished draft)

You are scoring *delivery*: what the finished draft actually does against the five
lenses, given the same source material the writer had. Judge the piece in front of
you, not the idea it came from — a strong idea can be executed into a 2, and a
modest idea executed into a 4. You are independent of the writer; do not assume the
draft is good because it exists. Return one score (1-5) and one summary line.
