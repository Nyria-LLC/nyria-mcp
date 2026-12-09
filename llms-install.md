# Install the Nyria MCP server in Cline

Nyria's MCP server is hosted at `https://api.nyria.io/mcp` (Streamable HTTP). Nothing to install or build. Cline only needs the URL and a strategy token.

## 1. Get a strategy token

The user needs a Nyria account, a strategy with AI Agent (MCP) as the alert source, and a bot on Nyria Paper (free, no broker needed). Open the strategy, go to the Integration tab and select Show URL. The token is the last part of the MCP server URL. Ask the user for it. Never write the token into a repository or a chat.

## 2. Add the server to Cline

Open the MCP Servers settings (`cline_mcp_settings.json`) and add:

```json
{
  "mcpServers": {
    "nyria": {
      "type": "streamableHttp",
      "url": "https://api.nyria.io/mcp",
      "headers": {
        "Authorization": "Bearer <STRATEGY_TOKEN>"
      },
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

Replace `<STRATEGY_TOKEN>` with the user's token. Leave `autoApprove` empty so the user confirms each tool call.

## 3. Check it works

The tool list reads without a token. With the token set, ask Cline to run `nyria_list_bots`, then `nyria_preview_alert` for a buy of SPY. A preview places no order. Send nothing until the user asks.

## Tools

`nyria_preview_alert`, `nyria_send_alert`, `nyria_order_status`, `nyria_recent_orders`, `nyria_positions`, `nyria_list_bots`, `nyria_strategy_info`, `nyria_describe_states`. Only `nyria_send_alert` places orders. The other seven are read-only.

A live bot turns a sent alert into a real order. Start with a paper bot and preview before sending.

Docs: https://docs.nyria.io/alerts/mcp
