# tarpit-mcp

**Stop your hackathon team from wasting 24 hours building the wrong thing.**

Most teams don't lose at a hackathon because they can't code. They lose because they picked an idea with a structural problem nobody caught — and found out on Sunday afternoon.

This MCP gives Claude a Socratic ideation framework, built on YC's research into "tarpits" — categories of startup ideas that *look* appealing but have killed hundreds of companies due to broken market dynamics (credit: Dalton Caldwell & Michael Seibel). Claude without this gives generic advice. Claude *with* this runs a structured 6-step validation before you write a single line of code.

> **It won't tell you if your idea is good or bad. It asks questions until *you* figure it out.**

---

## What's an MCP?

MCP (Model Context Protocol) is a way to give Claude specialized tools and rules it wouldn't otherwise have. When you install tarpit-mcp, Claude gains 6 purpose-built ideation tools and a Socratic rulebook baked in — triggered automatically when you ask it to help validate your idea. It's not a prompt you paste in. It's a framework running *inside* Claude.

---

## Prerequisites

**Install Claude Code** (if you haven't already): [claude.ai/code](https://claude.ai/code)

That's the only requirement. Claude Code is free to get started.

---

## Install in 30 seconds

```bash
git clone https://github.com/DjordjeD/tarpit-mcp
cd tarpit-mcp
bash setup.sh
```

`setup.sh` installs `uv` (a fast Python package manager) if you don't have it, installs the MCP, and auto-configures Claude Code. Then restart Claude Code (or open a new session).

---

## Use it

**Have an idea already?**
```
I have a hackathon idea: [describe it]. Help me validate it.
```

**Starting from scratch?**
```
Help me ideate a hackathon project.
```

Claude will automatically pick up the framework and walk you through everything.

---

## What Claude will do

Behind the scenes, Claude runs 6 tools in order — you'll just experience it as a conversation:

1. **Read its operator manual** (`start_here`) — loads the rules for running this session
2. **Pin down your real customer** (`customer_interrogate`) — forces a specific human name, not "users" or "developers"
3. **Score against 12 tarpit patterns** (`tarpit_check`) — flags structural market failures with a 🔴/🟡/🟢 + 0–100 risk score
4. **Detect chicken-and-egg traps** (`chicken_egg_analysis`) — marketplaces need both supply and demand; at a 48h hackathon, this is almost always fatal
5. **Match against YC's Requests for Startups** (`rfs_match`) — Summer 2024–2026, baked in
6. **Reality-check your scope** (`scope_check`) — can you actually ship a demo in your timebox?

Curious how the rules and Socratic stance work under the hood? See [CLAUDE.md](CLAUDE.md).

---

## Manual setup (if setup.sh doesn't work)

### Install uv first

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Claude Code

```bash
claude mcp add tarpit -- uv run --directory /path/to/tarpit-mcp tarpit-mcp
```

Or just open the cloned folder in Claude Code — it has a `.mcp.json` that auto-connects.

### Claude Desktop

Find your config file:
- **Mac:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux:** `~/.config/claude/claude_desktop_config.json`

Add this (replace `/path/to/tarpit-mcp` with your actual clone path):

```json
{
  "mcpServers": {
    "tarpit": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/tarpit-mcp", "tarpit-mcp"]
    }
  }
}
```

Restart Claude Desktop. Done.

### Plain Python (no uv)

```bash
pip install mcp[cli]
pip install -e .
tarpit-mcp
```

Then configure your MCP client to run `tarpit-mcp` as the command.

### Verify it's working

```bash
uv run python -c "from tarpit_mcp.server import tarpit_check; import json; r=json.loads(tarpit_check('parking app')); print(r['overall_rating'])"
# Should print: 🔴 high tarpit risk
```

---

## FAQ

**"It says the tarpit MCP isn't connected."**
After running `setup.sh`, restart Claude Code completely (quit and reopen). For Claude Desktop, quit from the menu bar — don't just close the window.

**"I'm on Windows."**
`setup.sh` works in Git Bash or WSL. If you're on plain PowerShell, follow the Manual Setup section above.

**"I don't want to install uv."**
See the plain Python fallback above.

**"Niche ideas keep getting flagged as tarpits."**
They shouldn't. Apps for blind users, deaf users, wheelchair users, or any underserved community are explicitly excluded from tarpit logic. If you're seeing false positives, open an issue — it's a keyword matching bug.

**"Why isn't this on PyPI?"**
It will be. Clone and `setup.sh` for now.

---

## License

MIT.
