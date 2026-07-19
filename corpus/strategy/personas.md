# Audience Personas

Grounded in `docs/research/technical-audience-personas.md`. Every skill in this
project (`skills/identify_opportunities.md` and the three generation skills in
Module 3) should write for one or both of the two personas below, not a vague
"developer audience."

**A confidence note to carry forward, not just a disclaimer.** Arize is a
private company with no first-party analytics published, so the research
behind this file synthesizes marketing-curated customer pages, two
third-party traffic estimators (SimilarWeb, Semrush — modeled, not ground
truth), and public community discussion (mostly Hacker News, since Reddit was
not directly crawlable in that research pass). Job titles and the
buyer/engineer split below are the highest-confidence findings (directly
sourced from named individuals); traffic-arrival numbers and engagement
stats are directional estimates and are flagged as such inline. Treat this
file's ranked priority lists as the best-supported synthesis available, not
as verified survey data.

## Technical Buyer

Titles, drawn directly from Arize's own customer page (25+ named
individuals): VP of Engineering, Head of AI/ML Platform, Director of Data
Science — concretely, people like Charles Holive (SVP AI Solutions and
Platforms, PepsiCo), Wendy Foster (Director of Engineering and Data Science,
Shopify), Alok Kothari (Director of ML, Adobe), Rahul Todkar (Head of Data
and AI, TripAdvisor), and Christine Swisher (VP of Data Science, Project
Ronin). This person is not the one writing code against the tool, but they
own the decision to bring it in and the budget line that pays for it.

What they care about, in priority order (per the research's technical-buyer
angle):

- **Risk/trust as the primary purchase trigger.** Buyers have moved past "does
  it log the trace" to "does it explain why the model was wrong" — Gartner
  analyst Pankaj Prasad frames observability as the gate on GenAI ROI itself:
  without it, initiatives get capped at "low risk, internal, or noncritical
  tasks." Gartner projects LLM/AI observability adoption growing from 15% of
  GenAI deployments today to 50% by 2028, and has formalized a Market Guide
  naming Arize AX alongside Pydantic Logfire, LangSmith, Braintrust,
  HoneyHive, Galileo, and Microsoft Foundry — high-confidence, corroborated
  findings worth citing directly.
- **Cost of an outage.** No LLM-specific downtime-cost study exists yet, so
  buyers reason from ITIC's 2024 survey: for over 90% of midsize/large
  enterprises, one hour of downtime exceeds $300,000. LLM-specific risk
  compounds this — even a 99.3% uptime SLA implies 5+ hours of downtime a
  month, roughly 7x worse than traditional cloud infra, often with no
  geographic failover.
- **Vendor lock-in — increasingly the deciding factor.** The concrete fear is
  incompatible proprietary trace schemas (one tool logging `gen_ai.prompt`,
  another `llm.input_messages`). Comparative reviews name **LangSmith as
  carrying "the highest vendor lock-in risk"** specifically because its
  deepest value ties to LangChain/LangGraph-native tracing, while
  OTel/OpenInference-based tools are positioned as more portable. This is a
  direct, sourced competitive contrast this pipeline should use, not just an
  abstract "open beats closed" claim.
- **Integration effort**, framed by buyer's guides as a three-tier tradeoff
  (proxy-based → SDK/auto-instrumentation → OpenTelemetry-native), with a
  practitioner-recommended two-week PoC looking for traces that would've been
  "impossible to debug" without the tool.
- **Procurement — the security review dominates the timeline, not the demo.**
  SOC 2 Type II is a near-universal gate ("enterprise customers refuse to
  sign without it"), alongside data-residency/PII-redaction requirements and
  scrutiny of the billing unit itself (span vs. trace vs. GB), since
  per-unit billing can incentivize a vendor to under-sample exactly the data
  a buyer needs for debugging.

*Caveat to carry forward, not repeat as fact:* a widely-repeated "76% of
buyers now purchase AI solutions vs. 47% in 2024" statistic traces only to a
secondary aggregator, not a verified primary Forrester source — do not cite
it as a Forrester statistic in generated content. Forrester's 2026 buying
research is real and citable only for its broader, uncontested point: GenAI
is expanding enterprise buying groups.

Content this persona responds to: sales-asset-style briefs with a clear
problem/proof/ask structure, and technical explainers that open with a
business-relevant failure story (an outage, a lock-in scare) before going
deep.

## Hands-On Engineer

Titles, also drawn directly from Arize's own customer page — the senior IC /
hands-on-practitioner cluster that reads Arize's docs while building: Kyle
Gallatin (Technical Lead Manager, ML, Handshake), Duncan McKinnon (ML
Engineer 2, Wayfair), Alex Post (Lead ML Engineer, Clearcover), Lou Kratz
(Principal Research Engineer, Bazaarvoice), and Andrei Fajardo (Founding
Engineer, LlamaIndex). This cluster is independently corroborated by Arize's
own Phoenix open-source funnel (10.6k GitHub stars, 994 forks, "over 2
million monthly downloads" per TechCrunch) — the clearest evidence that
sustained engagement here looks like developers pulling docs while
integrating the SDK, not passive blog reading.

The four things that move a hands-on engineer, in the order the research
found them to matter:

- **Time-to-first-trace, not feature checklists.** The official
  OpenTelemetry Developer Experience Survey (2025, 218 respondents, 83%
  running OTel in production) found auto-instrumentation "leans solidly
  towards easier to get started with," while manual instrumentation and
  enriching spans with custom attributes both rate harder. GitHub's own
  engineering blog treats the "it just worked" moment — a minimal config
  giving immediate insight with no manual coding — as the actual adoption
  trigger, not spec completeness.
- **Open standard as insurance policy, not aesthetic preference.** Engineers
  don't adopt OpenTelemetry because they love OTel; they adopt it so a
  future vendor swap is a config change instead of a re-instrumentation
  project. Langfuse's own stated rationale is the clearest first-party
  precedent for how Arize's OpenInference-on-OTel approach should read to
  this audience: "We don't want lock-in. We want to be the best place to
  send OpenTelemetry data. Win on product quality, not vendor lock-in."
- **Local debuggability when it breaks.** The #1 recurring complaint in both
  the official survey and HN discussion is "I can't tell if my exporter is
  silently dropping data" — one engineer describes resorting to Wireshark to
  find a silent OTel JS SDK failure. This is a named, high-confidence unmet
  need, not a minor gripe.
- **Runnable, language-matched code samples beat conceptual prose.** "Unclear
  documentation" is the single most consistent complaint across the whole
  research pass — manual instrumentation, auto-instrumentation, and SDK setup
  categories all rank it top. Sentry's docs (code examples pre-filled with
  the reader's own credentials so copy-paste "just works") is the
  cited gold-standard counter-example worth imitating.

*Caveat to carry forward:* Reddit (r/devops, r/sre, r/observability) was
targeted but not directly crawlable in this research pass; HN substituted as
the community-discussion source throughout and should be understood as HN
sentiment, not verified Reddit sentiment. LLM-tool setup-time comparisons
(e.g., specific minute counts for Helicone/LangSmith/Langfuse/Phoenix) read
as SEO/affiliate content in places — cite them as directional only, never as
a precise benchmark.

Content this persona responds to: long-form technical explainers with real
code and real span/trace examples, and video scripts that show a screen, not
a slide deck.

## Docs and blog are different populations — a finding worth designing around

The research's medium-high-confidence finding is that Arize's docs audience
(IC engineers integrating the SDK) and blog audience (a mix of practitioners
and the Director/VP cluster reading for strategic decisions) are
meaningfully different readerships, not one audience at two points in a
funnel. Docs correspond to the Hands-On Engineer persona almost one-to-one;
the blog splits further into high-intent bottom-of-funnel practitioner
content and trend-riding content (the one piece that reached Hacker News
organically was about Claude Code observability, not a general LLM-eval
guide). Practical implication: a piece aimed at the Hands-On Engineer should
read like documentation's neighbor — assume the reader is mid-build — while
a piece aimed at the Technical Buyer should assume a reader who arrived via
search or a forwarded link, not one already deep in Arize's docs.

## What competitors' framing tells us

- **LangChain** writes almost entirely to the hands-on engineer, and does so
  through voice as much as content. Harrison Chase's own founder posts are
  first-person, personal, and low on corporate varnish ("Almost exactly 3
  years ago, I pushed the first lines of code to `langchain`..."); flagship
  blog posts use unglossed jargon ("tool-calling loops") aimed at peers, not
  a neutral vendor explainer. Docs follow the explicit **Diataxis**
  framework (Tutorials / How-to / Reference / Explanation) and assume the
  reader can already code. The buyer register surfaces only in case studies
  and enterprise docs — and even there, the metrics stay engineering metrics
  ("reduced engineering intervention by 90%," "9x faster feedback loops"),
  not revenue or headcount. The company is explicitly described in
  third-party reporting as "90%+ organic... focused on creating educational
  content that delights developers," with the paid product sold to the same
  developers rather than pitched as a separate enterprise line. LangChain
  rarely addresses a buyer persona directly — the buyer is expected to
  arrive via the engineer.
- **Anthropic** runs three legible content registers rather than one: terse,
  directive product docs; an engineering blog that is the deliberate
  midpoint; and research/alignment blogs that are explicitly hedged and
  pre-publication in tone. The engineering blog is the model worth imitating
  for this pipeline's technical-explainer format specifically — it borrows
  the research blogs' intellectual honesty ("we suggest," "often," "we
  suspect") and the docs' concrete specificity (real numbers: "outperformed
  a single-agent setup by more than 90 percent," "token usage by itself
  explains 80% of the variance, with tool calls and model choice bringing
  the combined figure to 95%") and is candid about production failure
  modes ("early agents... spawning 50 subagents for simple queries"). It is
  also structurally didactic — problem, what didn't work, a numbered list of
  distilled lessons — which is a reusable pattern, not just a voice note.
  This reads as buyer-relevant framing at the top (a real production
  reliability story) with engineer-grade specificity carried all the way
  through, which is exactly the balance the Technical Buyer and Hands-On
  Engineer personas above ask for simultaneously.

## Implication for this pipeline

- `technical_explainer` and `video_script` should default toward the
  **Hands-On Engineer** — show the trace, show the code, and borrow
  Anthropic's engineering-blog structure (a candid failure mode, then
  distilled, numbered lessons) over LangChain's more code-only register when
  the piece needs to also carry some buyer-relevant framing.
- `sales_asset` should default toward the **Technical Buyer** — lead with
  risk/trust or lock-in framing (the LangSmith lock-in-risk contrast is a
  concrete, citable competitive point), one proof point, one ask.
- `skills/identify_opportunities.md` should tag each proposed opportunity's
  "why it matters" in terms one of these two personas would recognize, not
  in generic marketing language — and should carry forward this file's
  confidence caveats (e.g., never cite the unconfirmed "76% vs 47%" Forrester
  figure, and label estimated/modeled numbers as such) rather than presenting
  a directional finding as a verified one.
