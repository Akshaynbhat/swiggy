# Swiggy CampusRun prototype (Team Aura, BNMIT)

Open `index.html` in a browser. Simulated mode works offline and logs every Swiggy MCP tool call.

Live mode (optional):
1. `npm i @modelcontextprotocol/sdk`
2. Get an access token for Swiggy MCP (Builders Club: mcp.swiggy.com/builders; localhost works without production approval).
3. `SWIGGY_TOKEN=... node proxy.mjs`
4. Check real argument names: open http://localhost:8787/tools?server=food and align the `args` objects in index.html (search for `mcp('food'`).
5. Click "Live (local proxy)". If the proxy fails, the app falls back to simulated data and says so in the console.

Note: real orders can be placed in live mode. Stop before `place_food_order` unless you mean to order.
