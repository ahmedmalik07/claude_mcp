# FAST MCP Sample

This repository contains a small sample FAST API app that exposes a simple MCP-like interface (tool manifest + execute endpoint),
and a lightweight CLI (`cli.py`) that can register MCP servers, list tools and call tools — this CLI is provided to emulate the
Gemini CLI's MCP workflows for local demo and recording.

Deadline: October 4th, 2025

## Files

- `app/main.py` - FastAPI server exposing MCP-like endpoints
- `cli.py` - Small CLI to register servers, list tools and call tools
- `requirements.txt` - Python dependencies
- `run.ps1` - PowerShell helper to start the server
- `tests/test_server.py` - small smoke tests

## Quick start (Windows / PowerShell)

1. Create a virtual environment and activate it (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Start the server (from project root):

```powershell
.\run.ps1
```

The server runs on `http://127.0.0.1:8000`.

3. In a separate terminal, register the server with the demo CLI and list tools:

```powershell
python cli.py register --alias local --url http://127.0.0.1:8000
python cli.py list

# Call a tool (example: echo)
python cli.py call --alias local --tool echo --input '{"text": "hello from CLI"}'
```

4. Recording for submission

- Start the server and show it running in a terminal.
- In another terminal, run `python cli.py list` to show the MCP server and its tools.
- Run `python cli.py call --alias local --tool echo --input '{"text":"test"}'` and show the output.

Record the screen while performing these steps and include the recording in your GitHub repository.

Notes about Gemini CLI integration

- This repo includes a small emulator CLI for the demo. If you have the official Gemini CLI that supports MCP, instead of `cli.py` you can register your running server with the official CLI following its documentation and then use `gemini mcp list` / `gemini mcp call ...` to demonstrate.

Repository and push instructions

- Remote repository (you provided): https://github.com/ahmedmalik07/claude_mcp.git

To push this project to that repository (run after creating a repo on GitHub or using the URL above):

```powershell
cd "C:\Users\ahmed\Desktop\All Projects\mcp_week12"
git init
git add .
git commit -m "FAST MCP sample server and demo CLI"
git remote add origin https://github.com/ahmedmalik07/claude_mcp.git
git branch -M main
git push -u origin main
```

Include your screen recording

- Record the demo (server + CLI listing + call) and add the resulting file to the repo under `recordings/demo.mp4` (or upload and link it in README if the file is large).

Demo automation script (Windows PowerShell)

I added `demo.ps1` to automate starting the server, running the demo CLI commands and saving their output to `demo_output.txt`. Use this script when recording your screen so the demo steps run consistently.

Usage (PowerShell, with venv activated):

```powershell
# Activate venv first
. .\.venv\Scripts\Activate.ps1
.\demo.ps1

# After the script finishes, review demo_output.txt for the CLI output
Get-Content .\demo_output.txt -Raw
```

The `demo.ps1` script starts the FastAPI server, registers the server alias `local`, lists tools and calls `echo` and `sum`. It stops the server when finished.

