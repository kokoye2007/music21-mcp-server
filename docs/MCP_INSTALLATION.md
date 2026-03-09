# MCP Installation Guide - Music21 Analysis Server

## Overview

The Music21 MCP Server provides professional music analysis capabilities through the Model Context Protocol. Compatible with **Claude, Gemini, Codex, and Qwen**.

## Prerequisites

- **Python**: 3.10 or higher
- **UV**: Recommended package manager (`curl -LsSf https://astral.sh/uv/install.sh | sh`)
- **Operating System**: Windows, macOS, or Linux
- **Memory**: Minimum 512MB RAM, recommended 2GB for large scores

## Quick Installation

### Method 1: Clone and Install (Recommended)

```bash
git clone https://github.com/brightlikethelight/music21-mcp-server.git
cd music21-mcp-server

# Install with UV (recommended)
uv sync

# Or with pip
pip install -r requirements.txt

# Configure music21 corpus
python -m music21.configure
```

### Method 2: Direct Installation

```bash
pip install git+https://github.com/brightlikethelight/music21-mcp-server.git
python -m music21.configure
```

## MCP Configuration by Platform

This server provides two entry points:

| Entry Point | Module | Best For |
|-------------|--------|----------|
| **Standard** | `music21_mcp.server_minimal` | Claude Code, Claude Desktop, Codex, VS Code |
| **Lazy-init** | `music21_mcp.server_gemini` | Gemini CLI, Qwen Code (faster startup) |

> **Note**: Replace `/path/to/music21-mcp-server` with the actual path to your cloned repository in all examples below.

---

### Claude Code

**Config file**: `.mcp.json` (project root, shared) or `~/.claude.json` (user-level)

Add to `.mcp.json` in your project root:

```json
{
  "mcpServers": {
    "music21": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_minimal"]
    }
  }
}
```

Or use the CLI:

```bash
claude mcp add music21 -- uv run --directory /path/to/music21-mcp-server python -m music21_mcp.server_minimal
```

**Scopes**:
- `local` (default) — private to you, one project
- `project` — shared via `.mcp.json` (version controlled)
- `user` — available across all projects

---

### Claude Desktop

**Config file**:
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`
- Linux: `~/.config/claude-desktop/config.json`

```json
{
  "mcpServers": {
    "music21": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_minimal"]
    }
  }
}
```

---

### Gemini CLI

**Config file**: `.gemini/settings.json` (project root) or `~/.gemini/settings.json` (user-level)

```json
{
  "mcpServers": {
    "music21": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_gemini"],
      "timeout": 30000
    }
  }
}
```

Uses `server_gemini` with lazy initialization — the core service only loads when the first tool is called, making tool discovery fast.

**Optional fields**: `env`, `cwd`, `trust`, `timeout`, `includeTools`, `excludeTools`.

---

### OpenAI Codex CLI

**Config file**: `~/.codex/config.toml` (global) or `.codex/config.toml` (project root)

> Codex uses **TOML** format, not JSON.

```toml
[mcp_servers.music21]
command = "uv"
args = ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_minimal"]
```

Or use the CLI:

```bash
codex mcp add music21 -- uv run --directory /path/to/music21-mcp-server python -m music21_mcp.server_minimal
```

**Optional fields**: `env`, `cwd`, `startup_timeout_sec`, `tool_timeout_sec`, `enabled`, `required`, `enabled_tools`, `disabled_tools`.

---

### Qwen Code

**Config file**: `.qwen/settings.json` (project root) or `~/.qwen/settings.json` (user-level)

```json
{
  "mcpServers": {
    "music21": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_gemini"],
      "timeout": 30000
    }
  }
}
```

Qwen uses the same JSON schema as Gemini CLI. Uses `server_gemini` for fast startup.

**Optional fields**: `env`, `cwd`, `trust`, `timeout`, `includeTools`, `excludeTools`.

---

### VS Code (Copilot / MCP Extension)

**Config file**: `.vscode/mcp.json` (project root) or VS Code settings

```json
{
  "mcp": {
    "servers": {
      "music21": {
        "type": "stdio",
        "command": "uv",
        "args": ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_minimal"]
      }
    }
  }
}
```

---

### Cursor IDE

```json
{
  "mcp": {
    "servers": {
      "music21": {
        "command": "uv",
        "args": ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_minimal"]
      }
    }
  }
}
```

---

### Zed Editor

Add to Zed settings:

```json
{
  "context_servers": {
    "music21": {
      "command": {
        "path": "uv",
        "args": ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_minimal"]
      }
    }
  }
}
```

---

### Continue.dev

```json
{
  "mcpServers": {
    "music21": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_minimal"]
    }
  }
}
```

---

## Cross-Platform Comparison

| Feature | Claude Code | Gemini CLI | Codex CLI | Qwen Code |
|---------|-------------|------------|-----------|-----------|
| Config format | JSON | JSON | TOML | JSON |
| Config file | `.mcp.json` | `.gemini/settings.json` | `.codex/config.toml` | `.qwen/settings.json` |
| Server module | `server_minimal` | `server_gemini` | `server_minimal` | `server_gemini` |
| Transport | `"type": "stdio"` | `"command"` key | `command` key | `"command"` key |
| CLI setup | `claude mcp add` | Manual | `codex mcp add` | Manual |
| Env var syntax | `${VAR}` | `$VAR` | TOML `[env]` | `$VAR` |

## Platform-Specific Installation

### macOS

```bash
brew install python@3.11 uv
git clone https://github.com/brightlikethelight/music21-mcp-server.git
cd music21-mcp-server
uv sync
python -m music21.configure
```

### Linux (Ubuntu/Debian)

```bash
sudo apt update && sudo apt install python3 python3-pip python3-venv
curl -LsSf https://astral.sh/uv/install.sh | sh
git clone https://github.com/brightlikethelight/music21-mcp-server.git
cd music21-mcp-server
uv sync
python -m music21.configure
```

### Windows

```powershell
winget install Python.Python.3.11
pip install uv
git clone https://github.com/brightlikethelight/music21-mcp-server.git
cd music21-mcp-server
uv sync
python -m music21.configure
```

## Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MUSIC21_CORPUS_PATH` | Custom path for music21 corpus files | Auto-detected |
| `MUSIC21_MCP_LOG_LEVEL` | Logging level (DEBUG, INFO, WARNING, ERROR) | INFO |
| `MUSIC21_MAX_SCORES` | Maximum scores in memory | 100 |
| `MUSIC21_MAX_MEMORY_MB` | Memory limit in MB | 512 |
| `MUSIC21_MCP_TIMEOUT` | Tool timeout in seconds | 30 |

### Advanced Configuration

Create a `.env` file in the project directory:

```env
MUSIC21_CORPUS_PATH=/path/to/custom/corpus
MUSIC21_MCP_LOG_LEVEL=INFO
MUSIC21_MAX_SCORES=20
MUSIC21_MAX_MEMORY_MB=1024
```

## Verification

Test your installation:

```bash
# Test basic functionality
python -m music21_mcp.launcher demo

# Test MCP server starts
python -m music21_mcp.server_minimal &
PID=$!
sleep 2
kill $PID

# Test with sample score
python -c "
from music21_mcp.tools import ImportScoreTool
tool = ImportScoreTool()
result = tool.execute(score_id='test', source='bach/bwv66.6', source_type='corpus')
print('Success!' if result['success'] else 'Failed!')
"
```

## Troubleshooting

### "Module not found" errors

```bash
# Ensure proper Python path
export PYTHONPATH="/path/to/music21-mcp-server/src:$PYTHONPATH"

# Or reinstall in editable mode
pip install -e .
```

### Music21 corpus issues

```bash
python -m music21.configure
```

### Server timeout on first call (Gemini/Qwen)

The `server_gemini` module uses lazy initialization. The first tool call may take longer as it loads the full music21 library. Increase timeout if needed:

```json
{
  "mcpServers": {
    "music21": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/music21-mcp-server", "python", "-m", "music21_mcp.server_gemini"],
      "timeout": 60000
    }
  }
}
```

### Memory issues with large scores

```bash
export MUSIC21_MAX_SCORES=5
export MUSIC21_MAX_MEMORY_MB=256
```

## Multiple Interface Support

This server also provides HTTP API and CLI interfaces as fallbacks:

```bash
# HTTP API server (port 8000)
python -m music21_mcp.launcher http

# CLI interface
python -m music21_mcp.launcher cli

# Show all available interfaces
python -m music21_mcp.launcher
```

## Support

- **Issues**: https://github.com/brightlikethelight/music21-mcp-server/issues
- **Discussions**: https://github.com/brightlikethelight/music21-mcp-server/discussions
