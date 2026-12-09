# Nyria MCP server

Nyria turns alerts into orders. This extension connects Gemini CLI to one Nyria strategy at `https://api.nyria.io/mcp`. A bot on that strategy places each alert as an order at the broker it runs on, or fills it on Nyria Paper, the free simulator.

## Tools

- `nyria_preview_alert`: shows how Nyria reads an alert. Places no order.
- `nyria_send_alert`: sends an alert to every bot on the strategy. A live bot places a real order. Returns an `order_id` for each order leg.
- `nyria_order_status`: looks up one order by `order_id`.
- `nyria_positions`: open positions on each broker account with a bot on the strategy.
- `nyria_recent_orders`: recent orders on the strategy.
- `nyria_list_bots`: bots on the strategy, with broker, live or paper, and status.
- `nyria_strategy_info`: the strategy's name, status, equity type and active bot count.
- `nyria_describe_states`: plain meaning of each status value Nyria returns.

`nyria_send_alert` is the only tool that places orders. The other seven are read-only.

## How to use it

- Run `nyria_list_bots` first to see whether the strategy has a live bot or only a paper bot.
- Run `nyria_preview_alert` before every `nyria_send_alert`, and send only what the user asked for.
- Confirm the ticker, action and direction with the user before sending to a strategy with a live bot. A live bot places a real order.
- After sending, call `nyria_order_status` with the returned `order_id` and report the status and fill as Nyria returns them.
- An alert needs a ticker and an action. Plain text works, and so does JSON such as `{ "ticker": "SPY", "action": "OPEN", "direction": "LONG" }`. The bot sets the order size.
- Never paste the strategy token into a chat, a file or a commit.

Docs: https://docs.nyria.io/alerts/mcp
