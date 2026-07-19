"""Centralized Arize AX tracing setup.

Import and call `configure_tracing()` once, before any LLM client
(OpenAI Agents SDK, MCP client/server) is created.
"""

import logging
import os

from arize.otel import register

logger = logging.getLogger(__name__)

_tracer_provider = None


def configure_tracing(verbose: bool = True):
    """Register the Arize AX tracer provider and attach instrumentors.

    Reads ARIZE_SPACE_ID, ARIZE_API_KEY, ARIZE_PROJECT_NAME from the
    environment. Fails gracefully (logs a warning, returns None) if
    credentials are missing so the app can still run without tracing.

    Pass verbose=False in an MCP server process — any stray stdout
    output from register() corrupts the MCP protocol.
    """
    global _tracer_provider
    if _tracer_provider is not None:
        return _tracer_provider

    space_id = os.environ.get("ARIZE_SPACE_ID")
    api_key = os.environ.get("ARIZE_API_KEY")
    project_name = os.environ.get("ARIZE_PROJECT_NAME", "content-marketing-automation")

    if not space_id or not api_key:
        logger.warning(
            "ARIZE_SPACE_ID / ARIZE_API_KEY not set — tracing disabled."
        )
        return None

    _tracer_provider = register(
        space_id=space_id,
        api_key=api_key,
        project_name=project_name,
        verbose=verbose,
    )

    from openinference.instrumentation.openai_agents import OpenAIAgentsInstrumentor

    OpenAIAgentsInstrumentor().instrument(tracer_provider=_tracer_provider)

    return _tracer_provider


def configure_mcp_tracing(verbose: bool = True):
    """Register tracing and attach the MCP instrumentor.

    Must be called (with verbose=False) before importing FastMCP in a
    server process, so no stdout output corrupts the MCP protocol.
    """
    tracer_provider = configure_tracing(verbose=verbose)

    from openinference.instrumentation.mcp import MCPInstrumentor

    MCPInstrumentor().instrument(tracer_provider=tracer_provider)

    return tracer_provider


def flush():
    if _tracer_provider is not None:
        _tracer_provider.force_flush()
