# Lansary agent examples

Working examples for [Lansary](https://lansary.com/agents/): source-linked intelligence on 328,000+ companies (ownership, public contract awards, customers and suppliers, filings) for agents and code. Search and the company brief are free. Paid calls cost credits from a free API key, or USDC by x402.

| Call | Price | Credits with a key |
| --- | --- | --- |
| Search, company brief, availability | Free | 0 |
| Supplier Status Check | US$0.025 | 1 |
| Company Snapshot | US$0.025 | 1 |
| A buyer's award feed, a specialist section | US$0.05 | 2 |
| Full company dossier | US$0.50 | 20 |

A free key holds **100 credits every month**. After that, US$1 buys 40 credits by card, with optional automatic top-up.

## Get a key

```bash
curl -X POST https://mcp.lansary.com/agent/v1/keys \
  -H 'content-type: application/json' -d '{"email":"you@company.com"}'
export LANSARY_API_KEY=lsk_live_...   # shown once
```

## Connect an agent

| Client | How |
| --- | --- |
| Claude (web, desktop, mobile, Cowork) | Add Lansary from the [connector directory](https://claude.ai/directory/connectors/lansary) |
| Claude Code | [mcp/claude-code.md](mcp/claude-code.md) |
| Cursor | [mcp/cursor.json](mcp/cursor.json) into `~/.cursor/mcp.json` |
| VS Code | [mcp/vscode.json](mcp/vscode.json) into `.vscode/mcp.json` |
| Any MCP client | `https://mcp.lansary.com/mcp` (Streamable HTTP, no sign-in) |

## Examples

| Example | What it does | Run |
| --- | --- | --- |
| [python/supplier_check.py](python/supplier_check.py) | Find a UK company, show what is held (free), run a Supplier Status Check (1 credit); `--dossier` adds the full dossier | `python3 python/supplier_check.py "Siemens Mobility"` |
| [node/supplier-check.mjs](node/supplier-check.mjs) | The same in Node 18+, no dependencies | `node node/supplier-check.mjs 00016033` |
| [langgraph/agent.py](langgraph/agent.py) | A LangGraph agent with all 41 Lansary tools over MCP | `python langgraph/agent.py "Is Siemens Mobility Limited a safe supplier?"` |
| [prompts/supplier-due-diligence.md](prompts/supplier-due-diligence.md) | A system prompt for supplier checks with Lansary's tools | Paste into any agent |

The Python and Node scripts and the LangGraph tool loading were run against the live API on 12 December 2026.

## Docs

- REST: https://mcp.lansary.com/agent/v1 (OpenAPI: https://mcp.lansary.com/agent/v1/openapi.json)
- MCP server card: https://mcp.lansary.com/.well-known/mcp
- Who wins public contracts with each buyer: https://lansary.com/buyers/

MIT licence.
