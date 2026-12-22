"""Keddeh Systems engineering MCP service; local development transport."""
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from task_check import check

ROOT=Path(__file__).resolve().parents[1]
server=FastMCP("keddeh-engineering",instructions="Use the engineering specification to define tasks and check completeness. A valid task is not proof of execution.",host="127.0.0.1",port=8787,stateless_http=True,json_response=True)
@server.tool(annotations=ToolAnnotations(readOnlyHint=True,openWorldHint=False))
def engineering_specification() -> str:
    """Return the canonical engineering task requirements."""
    return (ROOT/"TASK-SPECIFICATION.md").read_text()
@server.tool(annotations=ToolAnnotations(readOnlyHint=True,openWorldHint=False))
def validate_engineering_task(task: dict) -> dict:
    """Check a supplied task against required engineering fields without executing it."""
    errors=check(task,json.loads((ROOT/"task.schema.json").read_text()))
    return {"valid":not errors,"errors":errors,"executed":False}
@server.tool(annotations=ToolAnnotations(readOnlyHint=True,openWorldHint=False))
def native_execution_requirements() -> str:
    """Return native KEX architecture and acceptance requirements."""
    return (ROOT/"NATIVE-EXECUTION.md").read_text()
if __name__=="__main__":
    server.run(transport="streamable-http")
