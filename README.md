# Lansary agent examples

Working examples for [Lansary](https://lansary.com/agents/): source-linked intelligence on 328,000+ companies (ownership, public contract awards, customers and suppliers, filings) for agents and code. Search and the company brief are free. Paid calls cost credits from a free API key, or USDC by x402.

| Call | Credits with a key | Or by x402 |
| --- | --- | --- |
| Search, company brief, availability | 0 | Free |
| Supplier Status Check, company lookup, one company section | 1 | US$0.002 |
| A buyer's tender and award feed, a page of claims, evidence or relationships | 2 | US$0.005 |
| Company Snapshot | 10 | US$0.025 |
| Full company dossier | 10 | US$0.025 |

One credit is US$0.002. Your first key holds **100 free credits every month**, plus 500 welcome credits once you confirm your email and make a first call. After that, US$5 buys 2,500 credits by card, with optional automatic top-up.

## Get a key

No card or account needed. The email is optional; it unlocks the 500 welcome credits.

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
| [langgraph/agent.py](langgraph/agent.py) | A LangGraph agent with every Lansary tool over MCP | `python langgraph/agent.py "Is Siemens Mobility Limited a safe supplier?"` |
| [prompts/supplier-due-diligence.md](prompts/supplier-due-diligence.md) | A system prompt for supplier checks with Lansary's tools | Paste into any agent |

The Python and Node scripts and the LangGraph tool loading were run against the live API on 12 December 2026.

## Docs

- REST: https://mcp.lansary.com/agent/v1 (OpenAPI: https://mcp.lansary.com/agent/v1/openapi.json)
- MCP server card: https://mcp.lansary.com/.well-known/mcp
- Who wins public contracts with each buyer: https://lansary.com/buyers/

MIT licence.
