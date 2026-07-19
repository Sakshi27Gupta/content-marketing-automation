# Generate: Video Script

> Research basis: docs/research/video-script-structure.md — read that file
> before editing this one. It documents five research angles run in
> parallel: scene-heading conventions (screenplay's rigorous, locked scene
> numbering versus this format's total lack of a numbering standard), the
> voiceover/on-screen split (the two-column A/V script as the convention
> every dedicated source converges on), runtime pacing (wpm rates and a
> worked beat-by-beat breakdown), demo-video structure (the
> hook/problem/product-moment/proof/CTA arc), and script formatting
> standards more broadly. Every rule below traces back to one of those five
> angles.

Writes a scene-by-scene script for a 60-90 second technical explainer or
demo video, grounded in the opportunity's source material. Read
`skills/voice_and_style.md` first — this file only adds structure rules,
not voice rules. Per that file, this format's tone is conversational and
more enthusiastic than the other two formats, and it is the one format
that ends with an on-screen call-to-action line, not a worked example or a
written ask.

## Required format: numbered scenes, voiceover and on-screen text split

The research's clearest finding here is a contrast, not a rule to copy
directly: screenplay format has precise, decades-old scene-numbering
conventions (locked shooting-script numbers, lettered insertions like
`10A`/`10B` for anything added later) — and the short, non-narrative format
this skill writes has none of that apparatus. Every dedicated source the
research checked on explainer/demo/corporate scripting instead converges on
a completely different document shape: the **two-column A/V
(Audio/Visual) script** — one column for what's shown, one column for
what's said, no screenplay-style `INT./EXT.` scene headings at all. As the
research puts it, quoting Streamsemester directly: "Unlike the screenplay
format, which is governed by fairly precise guidelines that have evolved
since the beginning of moviemaking, the two-column or AV script format has
only a few guidelines, and there are even exceptions to those."

Because no numbering standard exists for this format, the research's own
recommendation is to "Pick one lightweight convention and hold it
consistently" — sequential integers, timecodes, and narrative-beat labels
all show up in real practice, with no one of them being "the" standard.
This skill picks the simplest of those and holds it fixed: plain
sequential integers, `## Scene 1`, `## Scene 2`, and so on. That is a
formatting choice made *because* the research found no stronger
convention to defer to — not a claim that numbered scenes are how the
industry actually writes these scripts.

For the voiceover/on-screen split itself, the research found the AV
script's two columns map onto two labeled fields per scene, since a
single-column markdown document has no literal columns to work with.
On-screen text is never its own third column in any source the research
checked — it's nested inside the visual/video column alongside camera
direction and graphics — so this skill keeps it as one field, not two. And
because, per the research, "no universal reserved label for on-screen text
exists," this skill is free to fix its own labels rather than reach for an
industry term that doesn't exist:

```
## Scene 1
**Voiceover:** <what is spoken aloud in this scene>
**On-screen:** <what appears on screen — UI, text overlay, or visual —
kept short enough to actually read in this scene's runtime>
```

Every scene must have exactly one `**Voiceover:**` line and one
`**On-screen:**` line, synchronized to the same moment. The research's own
AV-script rule of thumb — "for every audio moment, decide what the viewer
should see" — applies at the scene level here, not just the sentence
level: whatever is on-screen in a scene has to match what the voiceover in
that same scene is saying.

## Scene sequence: the hook/problem/product-moment/proof/CTA arc

Structure every script as this arc, per the research's demo-video-structure
angle: this stage order is what roughly 14 independent production and
marketing sources converge on for software/technical demo videos,
descended from PAS (Problem-Agitate-Solution), AIDA, and StoryBrand
framing rather than one single named, trademarked model.

1. **Scene 1 — Hook.** Open on the buyer's problem or a quantified cost —
   explicitly not the company name, logo, or a feature list. This is the
   convergent finding across every demo-script source the research
   checked: open on the pain, not the product.
2. **Scene 2 — Problem/agitation.** Deepen the pain with one specific,
   concrete scenario pulled from the source material (an agent silently
   picking the wrong tool, a trace missing a span) — the direct PAS
   "agitate" beat, grounded in the opportunity's sources, not an abstract
   industry frustration.
3. **Scene 3 — Product/"aha" moment.** This is the largest scene, both in
   words and in runtime. Use "Tell-Show-Tell": state the capability, show
   it, restate the benefit. Per the research's "Rule of Three," show at
   most 2-3 things exceptionally well rather than a full feature tour, and
   narrate the outcome the viewer should take away rather than a
   click-by-click play-by-play.
4. **Scene 4 — Proof (include only if the source material genuinely
   supports one).** One concrete, specific data point or credibility
   signal drawn from the source's own material — never an invented metric
   or customer name. Per the research, this beat is "frequently inserted
   right before the CTA... to counter skepticism at peak interest," not
   spread earlier in the script — which is why it sits here, immediately
   before the close.
5. **Scene 5 (or Scene 4 if no proof point exists in the sources) — CTA.**
   One specific, low-friction next step, stated as the scene's on-screen
   line — never a vague "learn more."

## Runtime pacing

- Plan narration at roughly **150 words per minute** as the safe planning
  rate for a technical, jargon-heavy script (160 wpm as a brisk upper
  bound). This reconciles the research's two independently published
  word-count formulas — Yum Yum Videos: "160 written words = 1 minute of
  audiovisual content"; Vidico: "every 150 words equals roughly 1 minute
  when voice actors read at a natural pace" — against general
  speaking-rate research that centers on roughly the same number.
- Target **150-160 words for a 60-second script, 225-240 words for a
  90-second script.** State the estimated total runtime in one line at the
  very top of the draft body, above Scene 1 — e.g. `**Estimated runtime:**
  ~75 seconds`.
- Use the research's own worked example as the default pacing template for
  a 75-second, 5-scene script at 150 wpm, adjusting word counts
  proportionally for a shorter or longer target runtime: Hook ~8s (~20
  words, state the problem directly, no branding yet), Problem ~15s (~38
  words, agitate why it matters technically), Product moment ~30s (~75
  words — the largest block, matching Scene 3 above), Proof ~12s (~30
  words, one metric or credibility point), CTA ~10s (~25 words, one clear
  next step) — roughly 75 seconds and 188 words total across 5 scenes.
- Treat "seconds per scene" as a number this skill derives for planning
  purposes, not a citable industry rule — the research is explicit that no
  source it checked publishes a standardized per-scene duration figure.
  Scene length should fall out of the beat-timing template above (roughly
  8-30 seconds per scene) rather than being imposed as a fixed rule
  independent of it.

## What to avoid

- Do not use screenplay-style scene headings (`INT./EXT. LOCATION – TIME OF
  DAY`) or locked, lettered scene numbers — per the research, that
  apparatus exists to coordinate a multi-week shoot under revision, which
  a sub-90-second script has no analog for.
- Do not add a third column or field for on-screen text — every source the
  research checked nests it inside the same visual field as camera
  direction and graphics, never as a structurally separate item.
- Do not show more than 2-3 product capabilities in the product-moment
  scene — per the research's "Rule of Three," a scripted demo should scope
  tighter than a full feature tour.
- Do not invent a proof-point metric, customer name, or quote that isn't in
  the source material — if the source has no concrete proof point, drop
  Scene 4 rather than fabricating one.
- Do not present "seconds per scene" as a documented industry standard in
  the script's own framing — it's a number this skill derives for
  planning, per the research's explicit caveat that no such standard is
  actually published.
- Do not write multi-speaker dialogue or camera/production direction —
  this is a single voiceover script, and on-screen lines describe content,
  not cinematography.
