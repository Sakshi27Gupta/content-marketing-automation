---
source: ingest/sources/common-ai-agent-failures-4.md, ingest/sources/on-agent-frameworks-and-agent-observability-4.md, ingest/sources/multi-agent-research-system-4.md
opportunity: corpus/opportunities/2026-07-20-multi-agent-research-system-4.md#why-agents-need-traces-not-logs-to-explain-silent-failures
format: video_script
approved: false  # human sets this to true to publish it
evaluation:
  # scores are 1-5, written by the system's judges; informational for the human reviewer
  voice_and_style:
    score: 4
    summary: "Strong voice match and evidence-first framing; the weakest point is one slightly generic line in Scene 2/5 that leans more marketing than the otherwise crisp, mechanism-driven style."
  persuasiveness:
    score: 4
    summary: "Concrete hook and clear, usable takeaway, but it leans on a generic logs-vs-traces framing and the LangChain proof line is thin compared with the stronger Arize source evidence."
---

**Estimated runtime:** 60 seconds (landing-page demo)

## Scene 1 — [0:00–0:08]
**Visual:** A trace view opens on a failed agent run. The final answer looks normal, but the path is wrong: tool call, empty result, another tool call, then a polished response.
**On-screen:** “Everything returned 200.”
**Voiceover:** Your agent can look successful and still take the wrong path. Logs won’t show that. Traces will.

## Scene 2 — [0:08–0:18]
**Visual:** Zoom into one step: the agent calls a database with the wrong field name, gets back an empty list, and continues as if the answer were true.
**On-screen:** “Silent failures hide in the middle.”
**Voiceover:** That’s the problem with step-level checks. The tool responds normally, the HTTP status is fine, and the real failure is the decision the agent made before the call.

## Scene 3 — [0:18–0:45]
**Visual:** Switch to a trace waterfall / graph. Highlight the full decision path, then click the bad tool input and the empty return. Show the same run with spans that reveal the wrong query, the tool output, and the agent’s final conclusion.
**On-screen:** “See the path, not just the result.”
**Voiceover:** With traces, you can follow the control flow across each span — what the agent chose, what it sent, and what came back. That makes the failure obvious: the agent guessed a field, the database returned zero rows, and the model treated that as truth. You don’t have to infer the bug from a log line. You can see it in the trajectory.

## Scene 4 — [0:45–0:53]
**Visual:** Cut to a second trace that shows a loop: repeated status checks, repeated 200 responses, rising latency.
**On-screen:** “200 OK can still be a loop.”
**Voiceover:** LangChain says it plainly: agents are non-deterministic systems, so you only know their path after they run.

## Scene 5 — [0:53–1:00]
**Visual:** Product page CTA button appears over the trace view.
**On-screen:** “See it on your traces.”
**Voiceover:** Start with the run you already have, and find the failure your logs missed.
