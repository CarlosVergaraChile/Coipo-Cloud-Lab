# COIPO Cloud Lab

Create a Codespace on the setup/cloudflare-agents branch. The post-create command installs and configures the agents. If it fails, inspect the log and retry with `bash scripts/setup.sh`.

Sign in to each agent using its interactive login. In Claude run /reload-plugins. In the terminal run `codex mcp login cloudflare`. Inside Gemini use /mcp auth cloudflare. Verify available tools using read-only requests first. Do not commit tokens, alter DNS, deploy, or modify production without explicit authorization. Stop the Codespace when idle. Optional beta cf CLI is excluded pending explicit confirmation.

Official source: https://developers.cloudflare.com/agent-setup/prompt.md
