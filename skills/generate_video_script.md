# Generate: Video Script

> Research basis: docs/research/video-script-structure.md — read that file before
> editing this one. It documents five research angles: scene-heading conventions
> (screenplay's locked numbering versus this format's lack of any numbering
> standard), the voiceover/on-screen split (the two-column A/V script every
> dedicated source converges on), runtime pacing (wpm rates and a worked
> beat-by-beat breakdown with timecodes), demo-video structure (the
> hook/problem/product-moment/proof/CTA arc), and script formatting standards.
> Every rule below traces back to one of those five angles.

Writes a **production-ready storyboard for a 60-second demo video suitable for a
product landing page** — scene by scene, with an exact timestamp on every scene,
so someone could actually shoot or screen-record it, not just read it as an
outline. Read `skills/voice_and_style.md` first — this file only adds structure
rules, not voice rules. Per that file, this format's tone is conversational and
more enthusiastic than the other two, and it ends on an on-screen call-to-action
line, not a worked example or a written ask.

## What kind of video this is

This is a **demo video for a landing page**, not a generic explainer. The research
draws the line clearly: an explainer sells the problem; a demo sells the solution
by *showing the product work*. A landing-page demo targets a warmer,
problem-aware visitor who is already evaluating, so it should open on their pain,
spend most of its runtime showing the product actually doing the thing, back it
with one concrete proof point, and end on a single low-friction landing-page CTA.
Show the real thing — realistic data and UI state, matching real product timing on
screen (a 3-second process takes 3 seconds) — never "Acme Corp" placeholder demos,
which technical audiences immediately distrust.

## Required format: a timestamped storyboard

The research found no scene-numbering standard for short-form video (the opposite
of screenplay's locked, lettered numbering), and lists timecodes as one of the
accepted lightweight conventions. Because this is a *demo* whose whole value is
narration landing in sync with on-screen action, this skill uses **sequential
scenes each stamped with an exact start–end timecode**, and gives every scene the
three fields a producer needs — what's shown, what's on screen as text, and what's
said:

```
## Scene 1 — [0:00–0:08]
**Visual:** <the shot or screen-recording action a producer would capture — the
UI, the dashboard state, the b-roll, the demo step. Describe what happens, not just
what's on screen statically.>
**On-screen:** <text overlay shown this scene — kept short enough to read in the
scene's runtime>
**Voiceover:** <what is spoken aloud in this scene>
```

Every scene has exactly one `**Visual:**`, one `**On-screen:**`, and one
`**Voiceover:**` line, all synchronized to the same moment — the AV-script rule
"for every audio moment, decide what the viewer should see," applied at the scene
level. On-screen text stays nested as its own field (never a separate scene); the
`**Visual:**` field carries the shot/demo action and any graphics or camera
direction. State the total estimated runtime in one line at the very top of the
draft body, above Scene 1 — e.g. `**Estimated runtime:** 60 seconds (landing-page
demo)`.

## Scene sequence: the 60-second demo arc

Structure every script as this five-beat arc, scaled to exactly 60 seconds from
the research's worked beat-by-beat template (the demo-structure angle: ~14 sources
converge on hook → problem → product moment → proof → CTA, descended from PAS and
AIDA). Use these timestamps as the default, adjusting by a second or two only if a
beat genuinely needs it:

1. **Scene 1 — Hook `[0:00–0:08]` (~18-20 words).** Open on the buyer's problem or
   a concrete cost — explicitly not the company name, logo, or a feature list. The
   visitor decides within about eight seconds whether to keep watching.
2. **Scene 2 — Problem / agitation `[0:08–0:18]` (~25 words).** Deepen the pain
   with one specific, concrete scenario pulled from the source material (an agent
   silently picking the wrong tool, a trace missing a span) — the PAS "agitate"
   beat, grounded in the sources, not an abstract frustration.
3. **Scene 3 — Product / "aha" moment `[0:18–0:45]` (~65-70 words).** The largest
   beat, both in words and runtime — this is the demo. Use "Tell-Show-Tell": state
   the capability, show it happening on screen, restate the outcome. Per the "Rule
   of Three," show at most 2-3 things exceptionally well, and narrate the outcome
   the viewer should take away, not a click-by-click play-by-play. The
   `**Visual:**` field here carries the actual screen-recording action.
4. **Scene 4 — Proof `[0:45–0:53]` (~18-20 words).** One concrete, specific data
   point or credibility signal drawn from the source's own material — never an
   invented metric or customer name. Placed right before the CTA to counter
   skepticism at peak interest. If the sources contain no genuine proof point,
   drop this scene and give its seconds to the demo, rather than fabricating one.
5. **Scene 5 — CTA `[0:53–1:00]` (~15-18 words).** One specific, low-friction
   landing-page next step, stated as the scene's on-screen line — "Start free,"
   "See it on your traces," "Book a 20-minute demo" — never a vague "learn more,"
   and never two competing asks.

If there is no proof point in the sources, the arc becomes four scenes and the CTA
moves to Scene 4 — extend the demo beat to fill the freed time.

## Runtime pacing

- Plan narration at roughly **150 words per minute** (160 wpm as a brisk upper
  bound) — the rate the research's two independent word-count formulas and the
  general speaking-rate research all center on for clear, technical narration.
- Target **150-160 words total** for the full 60-second script. A jargon-heavy
  technical script should sit toward the lower end to leave room for pauses.
- The per-scene word counts above sum to roughly 150 words across 60 seconds. Treat
  the timestamps as the fixed frame and the word counts as the budget that has to
  fit inside them — if a scene's voiceover won't read aloud inside its timecode at
  150 wpm, it's too long; cut it.
- Treat "seconds per scene" as a planning figure this skill derives from the beat
  template, not a citable industry standard — the research is explicit that no
  source publishes a standardized per-scene duration.

## What to avoid

- Do not exceed 60 seconds or ~160 words — this is specifically a 60-second
  landing-page cut, not a 90-second explainer.
- Do not use screenplay-style scene headings (`INT./EXT. LOCATION – TIME OF DAY`)
  or locked, lettered scene numbers — that apparatus is for coordinating a
  multi-week shoot, which a 60-second demo has no analog for.
- Do not drop the timestamps or the `**Visual:**` field — a storyboard without the
  shot description and timing is just an outline, which defeats the point of this
  rewrite.
- Do not show more than 2-3 product capabilities in the demo scene — scope tighter
  than a feature tour.
- Do not invent a proof-point metric, customer name, or quote that isn't in the
  source material — if the source has no concrete proof point, drop Scene 4 rather
  than fabricating one.
- Do not write multi-speaker dialogue or cinematography direction beyond the shot
  action — this is a single-voiceover demo, and `**Visual:**` describes the
  on-screen content and demo action, not camera artistry.
