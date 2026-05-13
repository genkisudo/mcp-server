# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A minimal MCP (Model Context Protocol) server built with `FastMCP` that exposes a single tool for scraping onchain prop trading firm data from `onchainprop.wtf`. It communicates with AI clients over stdio.

## Setup & Running

```bash
# Install dependencies into the local venv
source .venv/bin/activate
pip install -r requirements.txt

# Run the MCP server (stdio transport — connect via an MCP client)
python server.py
```

## Architecture

Everything lives in `server.py`:

1. `FastMCP("OnchainPropServer")` — creates the MCP server instance.
2. `@mcp.tool()` — registers async functions as callable tools the AI client can invoke.
3. `fetch_prop_firms()` — the only tool: fetches the HTML page with `httpx`, parses `<table>` elements with BeautifulSoup, and returns pipe-delimited rows as a string.
4. `mcp.run(transport='stdio')` — starts the server; communication happens over stdin/stdout.

To add new tools, define an `async def` decorated with `@mcp.tool()`. The docstring becomes the tool's description shown to the AI.

## Dependencies

| Package | Purpose |
|---|---|
| `mcp` | FastMCP server framework |
| `httpx` | Async HTTP client |
| `beautifulsoup4` | HTML parsing |