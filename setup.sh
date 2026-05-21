#!/usr/bin/env bash
# tarpit-mcp setup script
# Run this once after cloning: bash setup.sh
# Supports: macOS, Linux, WSL (Windows)
# Configures: Claude Desktop and/or Claude Code

set -e

BOLD="\033[1m"
GREEN="\033[0;32m"
YELLOW="\033[0;33m"
RED="\033[0;31m"
RESET="\033[0m"

log()    { echo -e "${BOLD}$1${RESET}"; }
ok()     { echo -e "${GREEN}✓ $1${RESET}"; }
warn()   { echo -e "${YELLOW}⚠ $1${RESET}"; }
err()    { echo -e "${RED}✗ $1${RESET}"; }

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo ""
echo -e "${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo -e "${BOLD}  tarpit-mcp setup${RESET}"
echo -e "${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo ""

# ── Step 1: Check for uv ──────────────────────────────────────────────────────

log "Step 1/4: Checking for uv..."

if command -v uv &>/dev/null; then
    UV_VERSION=$(uv --version 2>&1 | head -1)
    ok "uv found: $UV_VERSION"
else
    warn "uv not found. Installing now..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    # Source the updated PATH (uv installer puts it in ~/.local/bin)
    export PATH="$HOME/.local/bin:$PATH"
    if command -v uv &>/dev/null; then
        ok "uv installed"
    else
        err "uv install failed. Please install manually: https://docs.astral.sh/uv/"
        exit 1
    fi
fi

# ── Step 2: Install tarpit-mcp ────────────────────────────────────────────────

log "Step 2/4: Installing tarpit-mcp..."
cd "$REPO_DIR"
uv sync --quiet 2>&1 || uv pip install -e . --quiet
ok "tarpit-mcp installed"

# Quick smoke test
if uv run python -c "from tarpit_mcp.server import tarpit_check; import json; r=json.loads(tarpit_check('parking app')); assert '🔴' in r['overall_rating']" 2>/dev/null; then
    ok "Smoke test passed"
else
    warn "Smoke test had an issue — server may still work, continuing..."
fi

# ── Step 3: Detect Claude Desktop config ─────────────────────────────────────

log "Step 3/4: Configuring Claude Desktop..."

if [[ "$OSTYPE" == "darwin"* ]]; then
    CLAUDE_CONFIG="$HOME/Library/Application Support/Claude/claude_desktop_config.json"
elif [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" || -n "$WSLENV" ]]; then
    # Windows / WSL
    WIN_APPDATA="${APPDATA:-$HOME/AppData/Roaming}"
    CLAUDE_CONFIG="$WIN_APPDATA/Claude/claude_desktop_config.json"
else
    # Linux
    CLAUDE_CONFIG="$HOME/.config/claude/claude_desktop_config.json"
fi

MCP_ENTRY=$(cat <<EOF
{
  "command": "uv",
  "args": ["run", "--directory", "$REPO_DIR", "tarpit-mcp"],
  "description": "Socratic hackathon ideation: tarpit detection, customer interrogation, YC RFS matching, scope check."
}
EOF
)

if [[ -f "$CLAUDE_CONFIG" ]]; then
    # Config exists — patch it with Python (safe JSON merge)
    python3 - <<PYEOF
import json, sys

config_path = "$CLAUDE_CONFIG"
entry = $MCP_ENTRY

try:
    with open(config_path) as f:
        config = json.load(f)
except (json.JSONDecodeError, FileNotFoundError):
    config = {}

config.setdefault("mcpServers", {})
if "tarpit" in config["mcpServers"]:
    print("  tarpit entry already exists — updating")
config["mcpServers"]["tarpit"] = entry

with open(config_path, "w") as f:
    json.dump(config, f, indent=2)
print("  Config updated successfully")
PYEOF
    ok "Claude Desktop configured: $CLAUDE_CONFIG"
    DESKTOP_CONFIGURED=true
elif [[ -d "$(dirname "$CLAUDE_CONFIG")" ]]; then
    # Directory exists but no config yet — create it
    python3 -c "
import json
config = {'mcpServers': {'tarpit': $MCP_ENTRY}}
with open('$CLAUDE_CONFIG', 'w') as f:
    json.dump(config, f, indent=2)
print('  Created new config file')
"
    ok "Claude Desktop configured (new config): $CLAUDE_CONFIG"
    DESKTOP_CONFIGURED=true
else
    warn "Claude Desktop config directory not found at:"
    warn "  $CLAUDE_CONFIG"
    warn "Claude Desktop may not be installed, or is installed somewhere non-standard."
    warn "To configure manually, add this to your claude_desktop_config.json:"
    echo ""
    echo '  "mcpServers": {'
    echo '    "tarpit": {'
    echo "      \"command\": \"uv\","
    echo "      \"args\": [\"run\", \"--directory\", \"$REPO_DIR\", \"tarpit-mcp\"]"
    echo '    }'
    echo '  }'
    DESKTOP_CONFIGURED=false
fi

# ── Step 4: Configure Claude Code (if installed) ──────────────────────────────

log "Step 4/4: Configuring Claude Code..."

if command -v claude &>/dev/null; then
    # Remove stale entry if it exists, then re-add
    claude mcp remove tarpit 2>/dev/null || true
    claude mcp add --scope user tarpit -- uv run --directory "$REPO_DIR" tarpit-mcp
    ok "Claude Code configured (user scope)"
    CODE_CONFIGURED=true
else
    warn "claude CLI not found — skipping Claude Code setup"
    warn "If you install Claude Code later, run:"
    warn "  claude mcp add tarpit -- uv run --directory $REPO_DIR tarpit-mcp"
    CODE_CONFIGURED=false
fi

# ── Done ──────────────────────────────────────────────────────────────────────

echo ""
echo -e "${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo -e "${BOLD}  Setup complete!${RESET}"
echo -e "${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo ""

if [[ "$DESKTOP_CONFIGURED" == true ]]; then
    echo -e "${GREEN}✓ Claude Desktop${RESET} — restart the app, then start a chat and say:"
    echo   "  \"Help me ideate a hackathon project.\""
    echo ""
fi

if [[ "$CODE_CONFIGURED" == true ]]; then
    echo -e "${GREEN}✓ Claude Code${RESET} — open this folder and say:"
    echo   "  \"Help me ideate a hackathon project.\""
    echo ""
fi

echo -e "Quick test to verify it works:"
echo -e "  ${BOLD}uv run python -c \"from tarpit_mcp.server import tarpit_check; print('OK')\"${RESET}"
echo ""
