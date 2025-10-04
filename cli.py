#!/usr/bin/env python
"""Simple CLI to register MCP servers locally and call their tools.

This is a demo / emulator CLI to show the MCP workflow when the
official Gemini CLI is not available.
"""
import argparse
import json
import os
from typing import Dict
import requests

REGISTRY_PATH = os.path.join(os.path.dirname(__file__), "servers.json")


def load_registry() -> Dict[str, str]:
    if not os.path.exists(REGISTRY_PATH):
        return {}
    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_registry(reg: Dict[str, str]):
    with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=2)


def register(alias: str, url: str):
    reg = load_registry()
    reg[alias] = url
    save_registry(reg)
    print(f"Registered {alias} -> {url}")


def list_servers():
    reg = load_registry()
    if not reg:
        print("No servers registered. Use 'register' first.")
        return
    for alias, url in reg.items():
        print(f"{alias}: {url}")


def list_tools(alias: str):
    reg = load_registry()
    url = reg.get(alias)
    if not url:
        print("alias not found")
        return
    r = requests.get(url.rstrip("/") + "/mcp/manifest")
    r.raise_for_status()
    data = r.json()
    print(json.dumps(data, indent=2))


def call_tool(alias: str, tool: str, input_text: str):
    reg = load_registry()
    url = reg.get(alias)
    if not url:
        print("alias not found")
        return
    payload = {"tool": tool, "input": json.loads(input_text)}
    r = requests.post(url.rstrip("/") + "/mcp/execute", json=payload)
    try:
        r.raise_for_status()
    except Exception:
        print("Error:", r.status_code, r.text)
        return
    print(json.dumps(r.json(), indent=2))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd")

    reg = sub.add_parser("register")
    reg.add_argument("--alias", required=True)
    reg.add_argument("--url", required=True)

    sub.add_parser("list")

    lt = sub.add_parser("tools")
    lt.add_argument("--alias", required=True)

    call = sub.add_parser("call")
    call.add_argument("--alias", required=True)
    call.add_argument("--tool", required=True)
    call.add_argument("--input", required=True)

    args = p.parse_args()
    if args.cmd == "register":
        register(args.alias, args.url)
    elif args.cmd == "list":
        list_servers()
    elif args.cmd == "tools":
        list_tools(args.alias)
    elif args.cmd == "call":
        call_tool(args.alias, args.tool, args.input)
    else:
        p.print_help()


if __name__ == "__main__":
    main()
