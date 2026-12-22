"""Keddeh Systems engineering MCP service; local development transport."""
import json, os, sys, base64
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from task_check import check
from task_store import TaskStore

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
def store():
    return TaskStore(os.environ["KEDDEH_TASK_DB"],json.loads((ROOT/"task.schema.json").read_text()))

@server.tool(annotations=ToolAnnotations(readOnlyHint=True,openWorldHint=False))
def read_engineering_task(task_id: str, revision: int | None = None) -> dict:
    """Read a persisted engineering task or historical revision."""
    return {"record":store().get(task_id,revision)}

@server.tool(annotations=ToolAnnotations(readOnlyHint=False,destructiveHint=False,idempotentHint=False,openWorldHint=False))
def populate_engineering_task(task_id: str, task: dict, expected_revision: int = 0) -> dict:
    """Persist a complete engineering task locally; does not execute the workload."""
    return store().put(task_id,task,expected_revision)

@server.tool(annotations=ToolAnnotations(readOnlyHint=True,openWorldHint=False))
def compute_population(text: str, matrix: list[int], prior_seed: str | None = None) -> dict:
    """Execute the experimental KEX population implementation and return its continuing state."""
    sys.path.insert(0,str(ROOT.parents[1]/"infrastructure/kex-vm/native"))
    from population import Population
    if len(text)>100000 or not 1<=len(matrix)<=1024:
        raise ValueError("input exceeds local service resource budget")
    if prior_seed is not None:
        raise ValueError("external seed decoding requires bounded decompression; use native local continuation until implemented")
    p=Population(matrix)
    p.populate(text)
    seed=p.seed()
    restored=Population.rehydrate(seed)
    if restored.text()!=text:
        raise RuntimeError("population roundtrip mismatch")
    return {"positions":len(p.addresses),"vocabulary":len(p.words),"seed":base64.b64encode(seed).decode(),"roundtrip":True,"implementation":"experimental population; not full KEX ENGINE"}

@server.tool(annotations=ToolAnnotations(readOnlyHint=True,openWorldHint=False))
def resolve_mathematical_workload(sentence: str, env_anchor: str = "NATURE") -> dict:
    """Execute the original Keddeh mathematical resolver; return its mathematical output, not an IL-LLM interpretation."""
    if len(sentence)>100000 or len(env_anchor)>1024:
        raise ValueError("input exceeds service resource budget")
    sys.path.insert(0,str(ROOT.parents[1]/"infrastructure/kex-vm/native"))
    from ultimate_resolve_engine import UltimateResolveEngine
    result=UltimateResolveEngine().execute_math_resolve(sentence,env_anchor)
    return json.loads(json.dumps(result,allow_nan=False))

if __name__=="__main__":
    server.run(transport="streamable-http")
