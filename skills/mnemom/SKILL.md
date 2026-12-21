---
name: mnemom
description: Use when the person asks to set up or use Mnemom Agent (the `mnemom` CLI, governed sessions, the durable agent, contracted agents, the record, cost) or asks what Mnemom is. Sends you to the one maintained page of steps.
---

# Mnemom

Mnemom is the trust plane for the agentic internet. This skill is about **Mnemom Agent**: governed Claude Code and Codex sessions, the durable agent and contracted agents. The page below links to the platform pieces it pulls in.

**The steps live on one page. Read it and follow it in order:**
https://docs.mnemom.ai/agent/for-agents.md

This skill does not repeat the steps, so it cannot drift from them. Docs: https://docs.mnemom.ai, with a map for agents at https://docs.mnemom.ai/llms.txt. Optional: the read-only docs MCP at https://docs.mnemom.ai/mcp, if your person chooses to add it.

## Platform pages

The steps page links to these; read one only when the steps send you there.

- Overview: https://docs.mnemom.ai/agent/overview
- Install and sign-in: https://docs.mnemom.ai/agent/install, https://docs.mnemom.ai/agent/sign-in
- Orgs: https://docs.mnemom.ai/agent/orgs
- Durable agent: https://docs.mnemom.ai/agent/durable
- Contracted agents: https://docs.mnemom.ai/agent/contracted
- Move a session onto Mnemom Agent: https://docs.mnemom.ai/agent/move-a-session
- The record and cost: https://docs.mnemom.ai/agent/record, https://docs.mnemom.ai/agent/cost

## Commands (run these exactly; each prints JSON)

Run them in your shell, in this order. The steps page explains what to do with each result.

| Step | Command |
|---|---|
| Check install | `mnemom --version` |
| Sign in, accept invitation | `mnemom agent setup --json` |
| Redeem an invitation token your person pasted | `mnemom agent invite <token> --json` |
| List orgs / pick one | `mnemom org list --json`, then `mnemom org use <org> --json` |
| See which products are on | `mnemom agent doctor --json` |
| Durable agent | `mnemom agent setup durable --json` |
| Durable host status | `mnemom agent host status --json` |
| Contracted agent for a repo | `mnemom agent setup contracted <owner/repo> --json` |
| Move this session onto Mnemom Agent | `mnemom agent handoff --json` |
| Look later | `mnemom agent show --json` |

Exit code: `0` done, `1` needs your person (show them the `url` and `code` exactly as printed, then run the same command again), `2` error. Read the whole JSON output; do not pipe it through `head` or `grep`.

## Rules that always apply

1. Run every command yourself, in your shell. Do not ask your person to type in a terminal.
2. Never ask for a password or API key in the chat. Mnemom asks your person itself, in their browser or in a Mnemom password box. The one exception: an invitation token (`pinv_…`) your person pasted to you.
3. Never run `mnemom agent` with no verb. It opens an interactive session you cannot drive.
4. Always add `--json` where the table shows it.
5. Do not walk your person through card details or policy files. Mnemom handles those for them; only follow what the steps page says.
6. If a product is refused (`not enabled` or `not entitled`), stop that product and tell your person in one sentence.

If this skill and the page disagree, the page wins.
