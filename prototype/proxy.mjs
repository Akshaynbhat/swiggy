// CampusRun live-mode proxy: browser -> this proxy -> Swiggy MCP servers (Streamable HTTP).
// Usage: npm i @modelcontextprotocol/sdk  &&  SWIGGY_TOKEN=<your OAuth access token> node proxy.mjs
import http from 'node:http';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js';

const URLS = { food: 'https://mcp.swiggy.com/food', dineout: 'https://mcp.swiggy.com/dineout', im: 'https://mcp.swiggy.com/im' };
const TOKEN = process.env.SWIGGY_TOKEN;
const clients = {};
async function client(server) {
  if (clients[server]) return clients[server];
  const transport = new StreamableHTTPClientTransport(new URL(URLS[server]), {
    requestInit: { headers: TOKEN ? { Authorization: `Bearer ${TOKEN}` } : {} },
  });
  const c = new Client({ name: 'campusrun-prototype', version: '0.1.0' });
  await c.connect(transport);
  return (clients[server] = c);
}
const send = (res, code, body) => {
  res.writeHead(code, { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type' });
  res.end(JSON.stringify(body));
};
http.createServer(async (req, res) => {
  if (req.method === 'OPTIONS') return send(res, 204, {});
  try {
    if (req.method === 'GET' && req.url.startsWith('/tools')) {
      const server = new URL(req.url, 'http://x').searchParams.get('server') || 'food';
      return send(res, 200, await (await client(server)).listTools()); // inspect real arg names
    }
    if (req.method === 'POST' && req.url === '/call') {
      let raw = ''; for await (const ch of req) raw += ch;
      const { server, tool, args } = JSON.parse(raw);
      const out = await (await client(server)).callTool({ name: tool, arguments: args });
      const text = out.content?.find(c => c.type === 'text')?.text;
      let data; try { data = JSON.parse(text); } catch { data = text ?? out; }
      return send(res, 200, data?.success !== undefined ? data : { success: !out.isError, data });
    }
    send(res, 404, { error: 'use POST /call or GET /tools?server=food' });
  } catch (e) { send(res, 500, { success: false, error: String(e.message || e) }); }
}).listen(8787, () => console.log('CampusRun MCP proxy on http://localhost:8787  (token ' + (TOKEN ? 'set' : 'MISSING') + ')'));
