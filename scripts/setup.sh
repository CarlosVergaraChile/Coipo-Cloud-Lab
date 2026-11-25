#!/usr/bin/env bash
set -u
failed=0
run() { echo "==> $*"; "$@" || { echo "FAILED: $*" >&2; failed=1; }; }
run npm install -g @anthropic-ai/claude-code @openai/codex @google/gemini-cli
if command -v claude >/dev/null; then
  run claude plugin marketplace add cloudflare/skills
  run claude plugin install cloudflare@cloudflare
else failed=1; fi
run npx -y skills add cloudflare/skills --skill '*' --yes --global
if command -v codex >/dev/null; then
  if ! codex mcp get cloudflare >/dev/null 2>&1; then run codex mcp add cloudflare --url https://mcp.cloudflare.com/mcp; fi
  run codex mcp list
else failed=1; fi
if command -v gemini >/dev/null; then
  if ! gemini mcp list | grep -q cloudflare; then run gemini mcp add --transport http --scope user cloudflare https://mcp.cloudflare.com/mcp; fi
  run gemini mcp list
else failed=1; fi
for agent in claude codex gemini; do run "$agent" --version; done
echo "OAuth and agent sign-in remain manual. No deployments performed."
exit "$failed"
