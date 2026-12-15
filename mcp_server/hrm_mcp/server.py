"""FastMCP server exposing the MAX HRMS REST API as MCP tools."""

import json
import logging
import re

from fastmcp import FastMCP

from .catalog import ENDPOINTS
from .client import client
from .config import API_BASE_URL

logger = logging.getLogger(__name__)

mcp = FastMCP(
    "MAX HRMS",
    instructions=(
        "Tools for the MAX HRMS (Horilla) HR management system: employees, "
        "companies, branches, departments, job positions, attendance, leave, "
        "payroll, recruitment, assets, helpdesk, projects, onboarding, "
        "offboarding and notifications. Use hr_ping to verify connectivity, "
        "hr_endpoints to discover endpoints (filter with query=), hr_request "
        "for arbitrary calls, or the named hr_* tools for specific endpoints. "
        "Every tool returns {status, ok, body}; check ok before trusting data."
    ),
)

_PATH_PARAM_RE = re.compile(r"\{(\w+)\}")
_ALLOWED_METHODS = {"GET", "POST", "PUT", "PATCH", "DELETE"}


def _resolve_path(path: str, params: dict) -> str:
    """Substitute {param} placeholders in a path template."""
    def repl(match):
        key = match.group(1)
        if key not in params:
            raise ValueError(f"Missing path parameter: {key}")
        return str(params.pop(key))

    return _PATH_PARAM_RE.sub(repl, path)


def _split_params(endpoint: dict, arguments: dict) -> tuple[dict, dict]:
    """Split caller arguments into path params and query params."""
    path_params, query_params = {}, dict(arguments or {})
    for name in _PATH_PARAM_RE.findall(endpoint["path"]):
        if name in query_params:
            path_params[name] = query_params.pop(name)
    return path_params, query_params


def _err(message: str, status: int = 400) -> dict:
    return {"status": status, "ok": False, "body": {"error": message}}


@mcp.tool
def hr_ping() -> dict:
    """Health check: verify MCP server connectivity and agent auth.

    Calls the backend capabilities endpoint and reports token diagnostics
    (refresh-token expiry, last refresh error). Returns ok=true when the
    agent token is valid and the API is reachable.
    """
    status = {
        "server": "MAX HRMS MCP",
        "api_base": API_BASE_URL,
        "token": client.token_status(),
    }
    try:
        res = client.get("/base/capabilities/")
        status["api_status"] = res["status"]
        status["authenticated"] = res["ok"]
    except Exception as exc:  # defensive: client should not raise
        status["api_status"] = 0
        status["authenticated"] = False
        status["error"] = str(exc)
    return status


@mcp.tool
def hr_endpoints(query: str | None = None) -> str:
    """List API endpoints exposed as MCP tools.

    Returns a JSON array of {name, method, path, description}. Pass `query`
    to filter by substring match on name/path/description (e.g. "employee",
    "attendance", "leave") — much faster than dumping all endpoints.
    """
    eps = ENDPOINTS
    if query:
        q = query.lower()
        eps = [
            ep for ep in eps
            if q in ep["name"] or q in ep["path"] or q in ep.get("description", "").lower()
        ]
    return json.dumps(
        [
            {
                "name": ep["name"],
                "method": ep["method"],
                "methods": ep.get("methods", [ep["method"]]),
                "path": ep["path"],
                "description": ep.get("description", ""),
            }
            for ep in eps
        ],
        indent=2,
        ensure_ascii=False,
    )


@mcp.tool
def hr_request(
    method: str,
    path: str,
    query_params: dict | None = None,
    body: dict | None = None,
) -> dict:
    """Call any MAX HRMS API endpoint directly.

    Use this for endpoints not covered by a named tool, or for exploratory
    calls. `path` is relative to /api/v1 (e.g. "/employee/employees/").
    Path placeholders like {id} are substituted from query_params.
    Allowed methods: GET, POST, PUT, PATCH, DELETE.
    """
    verb = (method or "").upper()
    if verb not in _ALLOWED_METHODS:
        return _err(f"Method must be one of: {', '.join(sorted(_ALLOWED_METHODS))}")
    params = dict(query_params or {})
    try:
        resolved = _resolve_path(path, params)
    except ValueError as exc:
        return _err(str(exc))
    try:
        return client.request(verb, resolved, params=params or None, json=body)
    except Exception as exc:
        logger.exception("hr_request failed: %s %s", verb, resolved)
        return _err(f"Request failed: {exc}", status=0)


def _register_named_tools() -> None:
    """Generate one MCP tool per catalog endpoint.

    Each tool wraps a single path and accepts an optional ``method`` argument
    so endpoints that serve several verbs (e.g. GET+POST+PUT+DELETE on a
    list/detail view) stay reachable through the named tool too.
    """
    for ep in ENDPOINTS:
        name = ep["name"]
        default_method = ep["method"].lower()
        allowed = {m.lower() for m in ep.get("methods", [ep["method"]])}
        path_template = ep["path"]
        description = (
            f"{ep['method']} {path_template} — allowed: "
            f"{', '.join(sorted(allowed))}. {ep.get('description', '')}"
        )

        def make_tool(ep=ep, default_method=default_method, allowed=allowed,
                      path_template=path_template, description=description):
            async def tool(
                params: dict | None = None,
                body: dict | None = None,
                method: str | None = None,
            ):
                verb = (method or default_method).lower()
                if verb not in allowed:
                    return _err(
                        f"Method {verb.upper()} not allowed; "
                        f"use one of: {', '.join(sorted(allowed))}"
                    )
                params = dict(params or {})
                path_params, query_params = _split_params(ep, params)
                try:
                    resolved = _resolve_path(path_template, path_params)
                except ValueError as exc:
                    return _err(str(exc))
                try:
                    return client.request(
                        verb.upper(),
                        resolved,
                        params=query_params or None,
                        json=body,
                    )
                except Exception as exc:
                    logger.exception("tool %s failed: %s %s", name, verb, resolved)
                    return _err(f"Request failed: {exc}", status=0)

            tool.__name__ = name
            tool.__doc__ = description
            return tool

        mcp.tool(name=name, description=description)(make_tool())


_register_named_tools()
