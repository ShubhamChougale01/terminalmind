# 🤖 TerminalMind

> **A document-aware agentic CLI that brings your AI assistant straight to the terminal — reference files, run tools, and have context-rich conversations without leaving your keyboard.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square)](https://www.python.org/)
[![MCP](https://img.shields.io/badge/MCP-Model%20Context%20Protocol-purple?style=flat-square)](https://github.com/modelcontextprotocol)
[![Groq](https://img.shields.io/badge/LLM-Groq%20%7C%20Llama%203.3-orange?style=flat-square)](https://console.groq.com)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

---

## What Is TerminalMind?

Most AI chat tools make you paste your files in manually, lose context between turns, and lock you inside a browser tab.

**TerminalMind** is different. It's a terminal-first AI assistant built on the **Model Context Protocol (MCP)** — an open standard for connecting AI models to tools, documents, and external systems. You run it from the command line, reference your documents by name, execute slash commands, and let the LLM call tools on your behalf — all in one session.

Think of it as a foundation for a **local AI assistant that actually knows your project**.

---

## Why Build This?

| Problem | What TerminalMind Does |
|---------|----------------------|
| Manually pasting files into chat | `@document_id` syntax injects file contents automatically |
| Re-explaining context every turn | Document context is persistent across the session |
| No tool execution | LLM can call MCP tools and iterate on results |
| Locked inside a browser | Runs entirely in your terminal |
| Hard to extend | Add a new MCP server and its tools appear instantly |

---

## Features

- **`@document` syntax** — Reference any document by ID and its contents are injected into your message automatically
- **`/command` syntax** — Trigger MCP-defined prompts (format, summarize, rewrite) with tab completion
- **Agentic tool loop** — The LLM can call tools, receive results, and reason across multiple steps before responding
- **Tab completion** — Press `Tab` after `@` or `/` to see all available documents and commands
- **Multi-server MCP** — Connect multiple MCP servers simultaneously; all their tools are aggregated and available
- **Async architecture** — Fully async for a responsive terminal experience even during long tool calls

---

## Quick Start

### Step 1 — Clone and enter the project

```bash
git clone https://github.com/ShubhamChougale01/terminalmind.git
cd terminalmind
```

### Step 2 — Configure your API key

```bash
# Edit .env and add your Groq API key
GROQ_API_KEY=your_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

Get a free API key at [console.groq.com/keys](https://console.groq.com/keys).

### Step 3 — Install dependencies

#### Option A — with uv (recommended, faster)

```bash
pip install uv
uv venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
uv pip install -e .
uv run main.py
```

#### Option B — with pip

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install groq python-dotenv prompt-toolkit "mcp[cli]==1.8.0"
python main.py
```

---

## Usage

### Basic Chat

Type any message and press Enter.

```
> What is the capital of France?
```

### Reference a Document

Use `@` followed by a document ID. The document's contents are automatically injected into your query.

```
> Summarize @deposition.md
> What are the key figures in @financials.docx?
> Compare @report.pdf with @deposition.md
```

Press `Tab` after `@` to see all available documents.

### Run a Command

Use `/` to trigger an MCP-defined prompt against a document.

```
> /format report.pdf
> /summarize deposition.md
```

Press `Tab` after `/` to see all available commands.

### Add More MCP Servers

Pass additional MCP server scripts as arguments. Their tools and documents are automatically aggregated.

```bash
python main.py path/to/my_server.py another_server.py
```

---

## How It Works

```
You type a message
        ↓
CLI detects @doc references → fetches document contents from MCP server
CLI detects /command → fetches MCP prompt definition
        ↓
Full context (message + documents + tools) sent to Groq LLM
        ↓
LLM decides to call a tool?
  Yes → Tool executed via MCP client → result returned to LLM → LLM continues
  No  → LLM response printed to terminal
        ↓
Next turn — full conversation history maintained
```

---

## Project Structure

```
terminalmind/
├── main.py              # Entry point — wires LLM, MCP servers, and CLI together
├── mcp_server.py        # MCP server — serves sample documents + read/edit tools
├── mcp_client.py        # MCP client — connects to servers, calls tools, reads resources
├── core/
│   ├── claude.py        # Groq LLM client wrapper
│   ├── cli.py           # Terminal UI — tab completion, history, styling
│   ├── cli_chat.py      # Chat handler — @doc injection, /command processing
│   ├── chat.py          # Base chat class — message loop + tool execution
│   └── tools.py         # Tool manager — aggregates tools from all MCP servers
├── ex.py                # Claude SDK usage example
├── generate_chart.py    # Generates a production readiness checklist (Excel)
├── pyproject.toml       # Project metadata and dependencies
└── .env                 # Runtime config (API key, model, uv flag)
```

---

## Sample Documents (Built-in)

The bundled MCP server ships with 6 sample documents to try immediately:

| Document ID | Type | Description |
|-------------|------|-------------|
| `deposition.md` | Markdown | Legal deposition transcript |
| `report.pdf` | PDF | Project report |
| `financials.docx` | Word | Financial summary |
| `contract.txt` | Text | Sample contract |
| `notes.md` | Markdown | General notes |
| `summary.txt` | Text | Executive summary |

> To add your own documents, edit the `docs` dictionary in `mcp_server.py`.

---

## Extending TerminalMind

### Add a New Document

Edit `mcp_server.py`:

```python
docs = {
    "myfile.md": "Your document content here...",
    # add more entries
}
```

### Add a New MCP Tool

In `mcp_server.py`, define a new tool using the FastMCP decorator:

```python
@mcp.tool()
def my_tool(input: str) -> str:
    """Description of what this tool does."""
    return process(input)
```

### Connect a Custom MCP Server

```bash
python main.py path/to/your_mcp_server.py
```

All tools, prompts, and resources from your server are immediately available in the session.

---

## Requirements

- Python 3.10+
- A [Groq API key](https://console.groq.com/keys) (free tier available)
- `groq`, `python-dotenv`, `prompt-toolkit`, `mcp[cli]>=1.8.0`

---

## Roadmap

- [ ] Persistent document storage (file system or SQLite)
- [ ] Streaming LLM responses
- [ ] Multi-turn tool call visualization
- [ ] Support for Anthropic Claude and OpenAI models
- [ ] Plugin system for MCP server discovery
- [ ] Web UI companion

---

## FAQ

**Can I use a different LLM?**
Currently wired to Groq (Llama 3.3). Swapping the LLM requires editing `core/claude.py` to point at a different API client.

**Does it store my documents anywhere?**
No. The bundled MCP server holds documents in-memory only. Nothing is written to disk unless you explicitly add persistence.

**Can I run it without a Groq key?**
Not for LLM responses, but you can explore the MCP server, client, and tool plumbing without making API calls.

**Is this production-ready?**
It's a well-structured prototype — a solid foundation to build on, not a finished product. The architecture is clean enough to extend into a production tool.

---

## Contributing

Open an issue or PR. The core extension points are `mcp_server.py` (new documents and tools) and `core/tools.py` (new tool integrations).

---

## License

MIT — free to use, modify, and build on.

---

<p align="center">Built for developers who want their AI assistant to live in the terminal, not the browser.</p>
