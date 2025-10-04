from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any

app = FastAPI(title="FAST MCP Sample Server")


class Tool(BaseModel):
    name: str
    description: str
    inputs: Dict[str, str]


# Simple in-memory tool registry
TOOLS = {
    "echo": {
        "name": "echo",
        "description": "Echo back the provided payload",
        "inputs": {"text": "string"},
    },
    "sum": {
        "name": "sum",
        "description": "Sum a list of numbers",
        "inputs": {"numbers": "list[float]"},
    },
}


@app.get("/mcp/manifest")
def manifest():
    """Return a manifest describing available tools (MCP-like)."""
    return {"tools": list(TOOLS.values())}


class ExecuteRequest(BaseModel):
    tool: str
    input: Any


@app.post("/mcp/execute")
def execute(req: ExecuteRequest):
    tool = req.tool
    if tool not in TOOLS:
        raise HTTPException(status_code=404, detail="tool not found")

    if tool == "echo":
        # Just return the input as-is
        return {"result": req.input}

    if tool == "sum":
        data = req.input
        nums = data.get("numbers") if isinstance(data, dict) else None
        if not isinstance(nums, list):
            raise HTTPException(status_code=400, detail="expected input.numbers list")
        try:
            s = sum(float(x) for x in nums)
        except Exception:
            raise HTTPException(status_code=400, detail="numbers must be numeric")
        return {"result": s}

    raise HTTPException(status_code=400, detail="unhandled tool")


@app.get("/")
def index():
    return {"message": "FAST MCP Sample Server. See /mcp/manifest and /mcp/execute"}
