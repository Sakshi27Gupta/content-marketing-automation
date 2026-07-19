#!/usr/bin/env bash
# scripts/verify_module2.sh
# One-off script: runs Module 2's real ingest pipeline against the locked-in
# demo source set from docs/PLAN.md, then confirms a trace landed in Arize AX.
# Run with: SSL_CERT_FILE=/etc/ssl/cert.pem bash scripts/verify_module2.sh
set -euo pipefail

python generate_content.py ingest \
  --source https://www.anthropic.com/engineering/multi-agent-research-system \
  --source https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/ \
  --source https://arize.com/blog/common-ai-agent-failures/ \
  --source https://blog.langchain.com/on-agent-frameworks-and-agent-observability/ \
  --source https://arize-ai.github.io/openinference/spec/ \
  --source https://opentelemetry.io/docs/specs/semconv/ \
  --formats technical_explainer,sales_asset,video_script \
  --num-opportunities 3

echo "--- Confirming trace in Arize AX ---"
ax spans export content-marketing-automation --limit 5 --days 1 --stdout
ax projects list --name content-marketing-automation
