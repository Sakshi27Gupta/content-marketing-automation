# Research: Voice and Style

Grounded in five research angles run in parallel via a custom Workflow script
(5 agents, within the 10-agent cap). Feeds `skills/voice_and_style.md`
(Task 2).

## arize-blog-voice

Based on a direct read of two Arize blog posts: [the role of OpenTelemetry in
LLM observability](https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/)
and [common AI agent failures](https://arize.com/blog/common-ai-agent-failures/).

**Sentence length and structure**: Deliberately bimodal — short, blunt
declaratives punctuate longer explanatory or compound sentences that build an
argument step by step. A four-to-six word sentence often lands a verdict right
after a longer setup sentence has done the reasoning. This creates a rhythm of
build-up-then-punchline rather than uniform paragraph-style prose.

**Vocabulary and technicality**: Moderately technical, and it front-loads
definitions before it lets jargon run free. Terms like telemetry, spans,
traces, and semantic conventions get defined plainly on first use ("telemetry
— the automated process of…"), then are used unglossed for the rest of the
post once the reader has been given the on-ramp. Conceptual/domain jargon
("parametric vs. contextual knowledge," "attention decay") gets the same
treatment: introduced with a one-line plain-English gloss, then used freely
afterward. It reads as written for practitioners who are smart but may be new
to this specific stack — not for total beginners and not for insiders only.

**Person and address**: Second person ("you") is the dominant mode for direct
reader address and stakes-setting ("you know that getting things to work...").
First-person singular shows up for grounding claims in lived experience
("Based on my experience," "I wanted to share"). "We" is used more sparingly,
for collective/industry-level claims or gentle self-deprecation about common
bad practice. It's a hybrid of practitioner-to-practitioner talk and
personal-essay framing, not corporate "we."

**Openings and closings**: Posts open by naming a shared pain point or an
uncomfortable truth about production reality before getting technical —
establishing that the author has been in the trenches, then earning the right
to explain. They close by pivoting from diagnosis to a value proposition or
call to action — reframing the core problem in one crisp line, then pointing
toward Arize's tooling/ecosystem as the answer, rather than ending on an
abstract summary.

**Headers and lists**: Headers tend to be descriptive, often phrased as
questions or plain problem statements ("What is OpenTelemetry?", "Retrieval
noise and context window overload") rather than clever or vague titles.
Lists/tables use short bolded labels paired with a sentence or two of
explanation each — scannable but not stripped to fragments; the explanatory
sentence after the label is doing real work, not just decorating it.

**Representative verbatim phrases** (each reproduced exactly as it appears in
the source post, under 20 words, quoted rather than the full articles out of
respect for copyright):
- "This is bad engineering." — https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/
- "If you want to increase quality, you need to increase velocity" — https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/
- "two sides of the same coin" — https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/
- "Agents are really confident liars." — https://arize.com/blog/common-ai-agent-failures/
- "You cannot manage agents with tools built for microservices." — https://arize.com/blog/common-ai-agent-failures/

*Confidence note*: This angle is grounded in a direct read of two real,
named Arize posts rather than secondary analysis — the highest-confidence
angle of the five.

## b2b-technical-marketing-voice

Drawn from Twilio's public design-system documentation, Google's developer
documentation style guide, Mailchimp's content style guide, Heavybit (a
developer-marketing-focused publisher), and two independent third-party
teardowns of Stripe's documentation. *Caveat carried forward from the raw
research*: no public "how Stripe writes" style guide exists from Stripe
itself, so Stripe's practices below are sourced via corroborating external
analysis, not a primary Stripe document.

1. **Write in second person, active voice, and plain language — define jargon
   inline rather than avoiding technical terms entirely.** Address the reader
   as "you," make the actor of every sentence explicit, and use standard,
   direct phrasing over marketing flourish. When a technical term is
   unavoidable, define it rather than either dumbing it down or assuming
   familiarity.
   Source: [Google Developer Documentation Style Guide — Highlights](https://developers.google.com/style/highlights)

2. **Front-load the point: one idea per paragraph, key information first,
   conditions before instructions.** Technical readers scan rather than read
   linearly for the reveal. State the conclusion or instruction first, then
   the supporting detail. Avoid ambiguous pronouns and idioms that don't
   translate for a global/non-native-English audience, and actively work
   against the "curse of knowledge" (assuming the reader already shares your
   context).
   Source: [Google Technical Writing courses — Technical Writing One](https://developers.google.com/tech-writing/one)

3. **Clarity beats cleverness, always — humor and personality are seasoning,
   never a substitute for being understood.** "It's always more important to
   be clear than entertaining." Voice/personality should demystify B2B jargon
   and translate expertise into plain terms rather than perform wit at the
   expense of comprehension; forced jokes read worse than none.
   Source: [Mailchimp Content Style Guide — Voice and Tone](https://styleguide.mailchimp.com/voice-and-tone/)

4. **Never overstate what the product can do, and keep terminology consistent
   — reliability is a voice trait, not just a QA concern.** Twilio's official
   voice pillars include "Reliable": use consistent names for the same
   feature everywhere, be explicit about what is and isn't possible, and
   never imply capability the product doesn't have.
   Source: [Twilio Paste Design System — Voice and Tone](https://paste.twilio.design/foundations/content/voice-and-tone)

5. **Tone is situational, not a single fixed register.** Twilio's system
   explicitly varies tone across a spectrum by context: direct and no-frills
   for errors/legal copy, balanced and confidence-building for onboarding,
   warmer and more celebratory at moments of task completion.
   Source: [Twilio Paste Design System — Voice and Tone](https://paste.twilio.design/foundations/content/voice-and-tone)

6. **Write outward toward the reader's problem, not inward toward your
   feature list** — and when you do announce something, lead with the
   problem it solves. Center content on the technical pain point the
   audience already has rather than starting from what the product just
   shipped.
   Source: [Heavybit — Editorial Strategy for Technical SaaS](https://medium.com/@heavybit/editorial-strategy-for-technical-saas-f26e2a67a273)

7. **Treat technical content as a shipped product: remove friction with
   working, runnable examples and optimize for a fast "happy path" before
   covering edge cases.** Two analyses of Stripe's documentation each
   contribute a distinct, non-overlapping piece of this principle rather
   than converging on the same claim: Mintlify's teardown confirms the
   credential-auto-injection detail directly ("a user's API test keys are
   automatically added to code samples, a subtle detail that makes for a
   great user experience"); Apidog separately reports the sequencing pattern
   (quickstart → concept → full reference, getting the reader to one working
   result before enumerating exceptions) and the organizational corollary
   ("a feature isn't shipped until its documentation is written, reviewed,
   and published") — this second half is sourced to Apidog only, not
   independently corroborated by Mintlify.
   Sources: [Mintlify — How Stripe creates the best documentation in the industry](https://www.mintlify.com/blog/stripe-docs); [Apidog — Why Stripe's API Docs Are the Benchmark](https://apidog.com/blog/stripe-docs/)

**Bonus (strategy-adjacent, not voice-specific)**: Consistency of publishing
cadence beats volume or polish, and documentation pages are frequently a
company's best-performing "marketing" content.
Source: [Heavybit Developer Marketing Guide](https://www.devmarketingguide.com)

*Caveat carried forward*: the session's WebSearch quota was already exhausted
when this task began, so this research was conducted via direct WebFetch
against known/discovered URLs and a DuckDuckGo HTML fallback rather than the
native WebSearch tool. Sources that returned 404s or thin content (an initial
GitLab handbook guess, a draft.dev sub-page, increment.com) were dropped
rather than cited from memory.

## cross-format-consistency

Based on direct retrieval of five publicly documented, named voice-and-tone
frameworks. *Caveat carried forward*: WebSearch was unavailable for this
session (quota exhausted), so sourcing relied on direct URL fetches — coverage
is deep on five frameworks rather than broad across many, and several other
well-known guides could not be verified this way (see below).

**The one idea every framework converges on**: **voice is constant; tone is
situational.** Every framework separates a fixed identity layer (who the
brand always is) from a variable modulation layer (how that identity gets
expressed given the reader's context/emotional state/format).

**Framework-by-framework**:

- **Mailchimp Content Style Guide** ([voice-and-tone](https://styleguide.mailchimp.com/voice-and-tone/), [homepage](https://styleguide.mailchimp.com/), [word list](https://styleguide.mailchimp.com/word-list/)) — states the principle explicitly: *"You have the same voice all the time, but your tone changes."* Voice = four fixed adjectives with definitions: **Plainspoken** ("we strip all that away and value clarity above all"), **Genuine** ("relate to customers' challenges... in a familiar, warm, and accessible way"), **Translators** ("only experts can make what's difficult look easy" — demystify jargon), **Dry Humor** ("weird but not inappropriate, smart but not snobbish"). Tone is keyed to the reader's emotional state, with the override rule *"it's always more important to be clear than entertaining."* Mechanism artifact: a shared Word List with standardized spellings and an explicit banned-words list (corporate jargon like funnel, incentivize, leverage, disruption, thought leader, learnings; slang like crushing it, killing it; harmful/outdated terms like blacklist/whitelist, grandfathered, slave/master, ableist language, "automagical").

- **Google Developer Documentation Style Guide** ([tone](https://developers.google.com/style/tone)) — reader stance as the consistency anchor: *"sound like a knowledgeable friend who understands what the developer wants to do."* Explicit instruction: *"aim for a conversational tone rather than a formal one"* and *"be human, let your personality show... but remember the primary purpose is to provide information."* Mechanism artifact: a family of linked rule pages every writer references regardless of doc type — [word list](https://developers.google.com/style/word-list), [jargon](https://developers.google.com/style/jargon), [contractions](https://developers.google.com/style/contractions), [inclusive language](https://developers.google.com/style/inclusive-documentation), [second person](https://developers.google.com/style/person), [active voice](https://developers.google.com/style/voice). Consistency check: read passages aloud.

- **Shopify Polaris** ([voice-and-tone](https://polaris-react.shopify.com/content/voice-and-tone)) — principle-based self-regulation instead of a banned-word list: plain language, contractions, targeted at 7th-grade reading level ("it's easiest for merchants to digest"); reader/humanity test ("Read it out loud. Does it sound like something a human would say? Ship it."); start sentences with verbs and be direct ("add apps" not "you can add apps"); minimalism as a voice trait ("only add content that's necessary for clarity").

- **GOV.UK / UK Government Digital Service** ([writing guidelines](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/right-tone/)) — a notable outlier: GOV.UK deliberately uses one tone across all content types rather than varying by situation. Defined tone: *"specific, informative, clear and concise, brisk, but not terse... but remain human (not a faceless machine), serious but not pompous."* Mechanism: *"picture your audience and write as if you were talking to them one-to-one, but with the authority of someone who can actively help,"* plus an anti-politeness rule ("there's usually no need to say 'please'") and a hard ban on offensive language. A useful counter-example to Mailchimp: instead of tone-shifts-with-emotion, GOV.UK collapses everything to a single register because its audience range (any citizen, any need) makes context-by-context tuning impractical at government scale.

- **Nielsen Norman Group — "The 4 Dimensions of Tone of Voice"** ([nngroup.com](https://www.nngroup.com/articles/tone-voice-users/)) — not a company brand guide but the industry-standard research framework many company guides build on. Defines tone as four independent, ratable dimensions: funny↔serious, formal↔casual, respectful↔irreverent, enthusiastic↔matter-of-fact, each a 3-point scale with a neutral midpoint. In usability testing, "casual, conversational, moderately enthusiastic tones performed best," but the right point on each dimension depends on user state.

**Cross-framework comparison of mechanisms** (portability across formats):

| Mechanism | Found in | Nature | Portability |
|---|---|---|---|
| Voice = fixed adjective set + definitions | Mailchimp | Judgment-encoded reference | High — a short rubric any format-generator can consult |
| Banned/avoid word list + preferred spellings | Mailchimp, Google | Deterministic lookup table | Highest — literally a find/replace or lint check |
| Reader/interlocutor stance ("knowledgeable friend," "one-to-one," "merchant-first") | Google, GOV.UK, Mailchimp | Judgment-encoded persona | High — a single sentence a model can hold in context |
| Tone-varies-by-reader-emotion principle | Mailchimp | Contextual rule | Medium — requires classifying the situation per format/moment |
| Single fixed tone (no variation) | GOV.UK | Simplicity-by-constraint | High for consistency, poor fit for genuinely different formats |
| Verb-first / active-voice / second-person sentence structure | Shopify, Google, GOV.UK | Grammatical pattern | High — applies the same whether in a script or an article |
| Reading-level target (e.g., 7th grade) | Shopify | Measurable constraint | High — scorable, deterministic |
| Read-aloud/"sounds human" test | Shopify, Google | Heuristic self-check | Medium — needs a human or model pass |
| Tone as scored dimensions (funny/serious, formal/casual, etc.) | Nielsen Norman Group | Quantified framework | High — same scale applies to any format |

**What's most reusable for a small article + one-pager + video-script
pipeline** (maps onto this repo's thin-harness/fat-skills split): (1)
**deterministic layer, in code**: a shared banned/avoid-word list +
preferred-spelling list (Mailchimp's, Google's model) and a reading-level
threshold (Shopify's model) — both are lookup-table or scoring operations
requiring no interpretation; (2) **judgment layer, in a skill file**: a short,
fixed voice card (3-5 adjectives with one-line definitions plus a reader-stance
sentence, combining Mailchimp's four pillars with Google's "knowledgeable
friend" pattern) that every format-specific generation prompt loads verbatim,
plus a small tone-by-format table (not tone-by-emotion, since a
content-automation pipeline knows its format in advance) — e.g., article =
patient/explanatory, one-pager = brisk/scannable (closer to GOV.UK's
register), video script = enthusiastic/conversational (closer to NN Group's
"enthusiastic" pole).

*Caveat carried forward*: several other well-known guides could not be
verified with a live source this session and are not cited above as fact —
Atlassian Design content guidelines, Salesforce Lightning Design System, IBM
Carbon Design System, Intercom's tone-of-voice post, HubSpot's
brand-voice-chart article, and GOV.UK's A-Z word list all returned 404s or
were otherwise unreachable via direct fetch. The "voice chart"
(adjectives-we-are / adjectives-we-are-not) format popularized in industry
writing about Mailchimp's process could not be re-verified with a live source
URL either.

## vendor-voice-comparison

Comparing one representative post from each vendor: [Anthropic — "How we
built our multi-agent research system"](https://www.anthropic.com/engineering/multi-agent-research-system),
[LangChain (Harrison Chase) — "On agent frameworks and agent
observability"](https://www.langchain.com/blog/on-agent-frameworks-and-agent-observability),
and [Arize — "LLM Observability for AI Agents and
Applications"](https://arize.com/blog/llm-observability-for-ai-agents-and-applications/).

**What's common across all three**:

1. **Precise, jargon-forward, engineer-to-engineer register.** None explains
   basic terms for a lay reader — all assume the reader already knows what an
   agent, a trace, or a tool call is.
   - Anthropic: *"a multi-agent system with Claude Opus 4 as the lead agent
     and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by
     90.2%"*
   - LangChain: *"chaining to workflow orchestration to tool-calling-in-a-loop"*
   - Arize: *"Agent observability tracks this full reasoning process at each
     step so developers can see exactly how the agent arrived at its final
     output."*

2. **Non-determinism named as the root problem** — near-identical language
   across all three for why agents specifically break observability norms.
   - Anthropic: *"Agents make dynamic decisions and are non-deterministic
     between runs, even with identical prompts. This makes debugging
     harder."*
   - LangChain: *"Agents are non-deterministic systems, so you have no idea
     what inputs or outputs to expect until you ship it."*
   - Arize (same idea, operational framing): *"Problems like context drift,
     bandwidth overload, tool misuse, and inefficient reasoning often go
     unnoticed until user experience breaks down."*

3. **Evidence/mechanism-led, not adjective-led.** Each backs claims with a
   named mechanism rather than superlatives.
   - Anthropic: rainbow deployments, resumption from checkpoints, full
     production tracing.
   - LangChain: *"We built LangSmith to work regardless of whether you used
     langchain, any of our other frameworks, or nothing at all."*
   - Arize: *"Tracing captures this entire journey, recording every step from
     the initial user action to the final response."*

4. **First-person plural grounding ("we").** All three write from inside the
   build, not about the industry in the abstract — Anthropic and LangChain
   more consistently than Arize.

**What differs**:

- **Anthropic — retrospective/postmortem voice.** Reads like an internal
  engineering journal externalized: narrative arc from prototype to
  production, confessional about failure modes, generous with specific
  numbers (90.2% eval lift, ~15x token cost) and war stories. Reflective and
  slightly self-effacing rather than argumentative.
  > *"When errors occur, we can't just restart from the beginning: restarts
  > are expensive and frustrating for users."*
  > *"The essence of search is compression: distilling insights from a vast
  > corpus."* — a more literary, almost aphoristic line uncharacteristic of
  > the other two.

- **LangChain — op-ed/thesis-defense voice.** Explicitly authored by a named
  individual (Harrison Chase) taking a position in a live industry debate ("do
  we even need frameworks anymore?"), structured as two stated beliefs he's
  defending. More rhetorical and punchy, with framework-vendor self-interest
  acknowledged head-on rather than hidden.
  > *"Agent frameworks are still useful, but only if they evolve as fast as
  > the models do."*
  > *"With agents, your app logic is documented in traces, not code."* — a
  > quotable, almost slogan-like line, more polemical than Anthropic's or
  > Arize's prose.

- **Arize — explainer/reference voice.** Closer to structured
  pillar/educational content than a single-moment engineering retrospective:
  organized around problem → solution → concept definitions (tracing, spans,
  sessions), written more in third person/instructional mode than as a
  first-person account of a specific system that was built and broke. Less
  narrative arc, more evergreen-reference in tone.
  > *"LLM observability is complete, real-time visibility into every layer
  > of an LLM-based system and its behavior from development to
  > production."*
  > *"Before your users run into issues, you'll want to catch a spike in
  > hallucinations, a jump in voice processing latency, or a drop in tool
  > call accuracy."*

**Net register difference**: Anthropic and LangChain both read as
individual/team accounts written in the heat of a specific build or argument
(storytelling and op-ed, respectively), while Arize reads as vendor-neutral
instructional content teaching the concepts rather than recounting one team's
specific failures and fixes — evidence-led in concepts and terminology, but
with the anecdote/war-story layer largely absent compared to the other two.

## developer-audience-tone-principles

*Caveat carried forward*: WebSearch was unavailable for this angle (session
search budget exhausted before angle searches could run), so this is built
from WebFetch against known authoritative style guides, credibility research,
and persuasion theory rather than a full 5-angle fan-out — 6 sources total.

**Core framework — why the two audiences need different tone**: the
Elaboration Likelihood Model (Petty & Cacioppo) explains the mechanism, not
just the pattern. High-motivation/high-expertise audiences (developers
evaluating a tool they'll live with) process via the **central route** —
"careful and thoughtful consideration of the true merits of the information
presented," producing attitude change that is "enduring, resistant" and
driven by argument strength. Lower-motivation/lower-expertise audiences (a
general business buyer scanning for a quick signal) default to the
**peripheral route** — where "the cues received by the individual... are
generally unrelated to the logical quality of the stimulus," e.g. source
credibility, production values, or a confident-sounding claim — and that
persuasion is more temporary. Source: [Wikipedia — Elaboration Likelihood
Model](https://en.wikipedia.org/wiki/Elaboration_likelihood_model). Hype
words and vague superlatives are peripheral cues; they read as noise (or
evasion) to an audience already equipped to demand the underlying argument.

**1. Avoid hype words / marketing superlatives.** Google's Developer
Documentation Style Guide (written specifically for a technical audience)
explicitly prohibits "buzzwords or technical jargon" and instructs writers to
avoid "wackiness, zaniness, and goofiness" and "being too cutesy," on the
grounds that "the primary purpose of the document is to provide information
to someone who's looking for it." Source: [developers.google.com/style/tone](https://developers.google.com/style/tone).
Contrast with Mailchimp's guide (broad small-business/consumer audience),
which explicitly endorses "genuine warmth," "dry humor," and adjusting tone
to the reader's emotional state ("consider the reader's state of mind... you
can adjust your tone accordingly"). Source: [styleguide.mailchimp.com/voice-and-tone](https://styleguide.mailchimp.com/voice-and-tone/).
The gap between these two guides is the clearest documented evidence that
developer-facing tone and general-business tone are different disciplines,
not the same discipline dialed up or down.

**2. Evidence over assertion.** The Stanford Web Credibility Research
guidelines (B.J. Fogg et al.) generalize this beyond developers, but the
mechanism maps directly: "Make it easy to verify the accuracy of the
information on your site" via citations, references, and links to source
material — "even if people don't follow these links, you've shown
confidence in your material."
The same guidelines warn to "use restraint with any promotional content" and
to "highlight the expertise in your organization" through credentials rather
than assertion. Source: [credibility.stanford.edu/guidelines.html](https://credibility.stanford.edu/guidelines.html).
A developer/technical buyer reading a claim with no benchmark, no
reproducible code sample, or no linked source treats the absence of evidence
as itself informative — the central-route behavior the ELM predicts for a
high-expertise audience.

**3. Precise terminology over vague superlatives.** Google's style guide
word list flags specific words as untrustworthy filler for a technical
reader: **"easy"** ("What might be easy for you might not be easy for
others. Try eliminating this word... the same meaning can be conveyed
without it.") and **"performant"** ("Avoid where possible. Instead, use a
more precise term."), with similar guidance for "simply," "actionable," and
"functionality" — the repeated instruction is "use a more precise term."
Source: [developers.google.com/style/word-list](https://developers.google.com/style/word-list).
Microsoft's style guide shows the limits of "simple" as a universal fix: its
brand voice principles ("warm and relaxed," "crisp and clear," "shun jargon")
are about readability, not technical precision — it optimizes for scanning
and plain language across a broad customer base, not for the terminological
exactness a developer needs to trust a claim. Source: [learn.microsoft.com/en-us/style-guide/brand-voice-above-all-simple-human](https://learn.microsoft.com/en-us/style-guide/brand-voice-above-all-simple-human).

**Synthesis table**:

| Dimension | Developer / technical-buyer tone | General business audience tone |
|---|---|---|
| Processing mode (ELM) | Central route — evaluates argument quality, seeks evidence | Peripheral route — responsive to heuristics, warmth, confidence cues |
| Vocabulary | Precise, falsifiable terms; replace "easy/simply/performant" with specifics (Google) | Plain, warm, occasionally humorous language is fine (Mailchimp) |
| Claims | Backed by links/citations/reproducible evidence; restraint on promotional content (Stanford) | Assertive claims + emotional framing tolerated if tone matches reader's state |
| Personality | Present but subordinate to information; no "wackiness" (Google) | Personality/wit is a primary brand asset (Mailchimp) |

**Sources**: [Google Dev Doc Style Guide — Tone](https://developers.google.com/style/tone);
[Google Dev Doc Style Guide — Word List](https://developers.google.com/style/word-list);
[Microsoft Writing Style Guide — Brand voice](https://learn.microsoft.com/en-us/style-guide/brand-voice-above-all-simple-human);
[Stanford Web Credibility Research](https://credibility.stanford.edu/guidelines.html);
[Wikipedia — Elaboration Likelihood Model](https://en.wikipedia.org/wiki/Elaboration_likelihood_model);
[Mailchimp Content Style Guide — Voice and Tone](https://styleguide.mailchimp.com/voice-and-tone/).

*Limitation carried forward*: the intended DevRel/developer-marketing-specific
searches (draft.dev, Heavybit, a16z/Twilio brand pages) either had no
matching content, were login-gated, or 404'd, and WebSearch itself was
blocked by an exhausted session quota. A dedicated developer-marketing source
on "why developers distrust marketing" (e.g. Draft.dev, Heavybit, or
Increment/Stripe) was not obtained and would need a fresh session with search
budget available. This is the thinnest of the five angles.

## Summary for skills/voice_and_style.md

- **Separate a fixed "voice" from a situational "tone."** Every
  cross-format-consistency source converges on this split (Mailchimp: "You
  have the same voice all the time, but your tone changes"; also Google,
  Shopify, NN Group). The skill should define a short, fixed voice card
  (adjectives + reader-stance sentence) plus a tone-by-format table (e.g.,
  blog post vs. one-pager vs. social), not a single monolithic register.

- **Default register is developer-central-route, not business-peripheral-route.**
  Arize's actual posts, the Anthropic/LangChain comparison, and the
  ELM-grounded developer-tone research all point the same direction: assume
  an audience that evaluates argument quality and evidence, not one swayed by
  warmth or confident-sounding claims. Concretely: avoid hype words and
  vague superlatives ("easy," "performant," "seamless," "revolutionary");
  back claims with named mechanisms, benchmarks, or reproducible examples
  instead of adjectives.

- **Define jargon on first use, then use it freely.** This is a directly
  observed trait of Arize's own posts (the on-ramp pattern) and is
  corroborated by the B2B-marketing research (define rather than avoid
  technical terms) and Mailchimp's "Translators" pillar ("only experts can
  make what's difficult look easy").

- **Use "you" as the default address, "I"/"we" for grounding, not corporate "we."**
  Arize's posts favor second-person direct address, first-person singular for
  lived-experience claims, and "we" only for collective/industry statements —
  this matches the "knowledgeable friend" / one-to-one reader stance found
  independently in Google's and GOV.UK's guides.

- **Encode a distinctive structural rhythm, not just adjectives**: pair a
  longer explanatory/setup sentence with a short, blunt declarative punchline
  (e.g., "This is bad engineering."). This is a specific, verified trait of
  Arize's real posts and is a stronger, more testable rule than generic
  "clear and concise" guidance.

- **Split the guide itself into a deterministic layer and a judgment layer**,
  per this repo's thin-harness/fat-skills philosophy: a banned/avoid-word
  list and any reading-level or word-count threshold belong in code/lint
  (Mailchimp's and Google's word lists, Shopify's 7th-grade target); the
  voice card, reader stance, and tone-by-format table belong in the skill
  file as judgment content. Flag as an open question for Task 2: whether to
  push Arize's blog voice toward more first-person/anecdotal register (closer
  to Anthropic/LangChain) or preserve its current vendor-neutral instructional
  register — the raw research documents the current state but does not
  resolve this choice.
