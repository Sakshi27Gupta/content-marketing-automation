---
source: ingest/sources/multi-agent-research-system-4.md, ingest/sources/on-agent-frameworks-and-agent-observability-4.md, ingest/sources/spec-2.md
opportunity: corpus/opportunities/2026-07-20-multi-agent-research-system-4.md#anthropics-50-subagent-failure-shows-why-orchestration-needs-observability-not-just-a-framework
format: video_script
approved: false
---

**Estimated runtime:** ~75 seconds

## Scene 1
**Voiceover:** Agents fail when orchestration is vague. Anthropic says early research agents spawned 50 subagents for simple queries and duplicated work.
**On-screen:** `Orchestration bug, not model quality`

## Scene 2
**Voiceover:** That is a control-flow problem. If the lead agent does not give clear boundaries, subagents drift, repeat searches, and burn tokens without improving the answer.
**On-screen:** `Vague delegation → duplicated work`

## Scene 3
**Voiceover:** This is where observability matters. A trace records the full execution path: the lead agent, each subagent, every tool call, and every retrieval step. OpenInference standardizes those AI-specific spans on top of OpenTelemetry, so you can see agent turns, tool usage, and nested control flow in one place.
**On-screen:** `Trace the agent turn`

## Scene 4
**Voiceover:** Anthropic says full production tracing helped them diagnose why agents failed and fix issues systematically. LangChain makes the same point: agent behavior is non-deterministic, so debugging, testing, and monitoring have to be part of the build.
**On-screen:** `Tracing reveals root causes`

## Scene 5
**Voiceover:** If your agent is doing too much, too often, or in the wrong order, inspect the trace. Start with the control flow.
**On-screen:** `See what your agent is really doing`
