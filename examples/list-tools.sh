#!/bin/sh
# Lists the tools the hosted Nyria MCP server offers. tools/list needs no token.
curl -s https://api.nyria.io/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' \
  | grep -o '"name":"nyria_[a-z_]*"' | cut -d'"' -f4
