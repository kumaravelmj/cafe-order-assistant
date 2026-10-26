# ☕ Bean & Brew — AI Café Assistant

An AI-powered coffee shop chatbot demo: browse the menu, ask questions, and
place orders through natural conversation. Built with FastAPI, LangGraph,
MCP (Model Context Protocol), Groq-hosted LLMs, and a React chat UI.

## Architecture

```
┌─────────────────┐      HTTP       ┌──────────────────┐      MCP (streamable-http)   ┌──────────────────┐
│  React chat UI   │ ───────────────▶│  Client (FastAPI) │ ─────────────────────────────▶│  Server (FastMCP) │
│   (frontend/)    │◀─────────────── │  LangGraph agent   │◀───────────────────────────── │  Tools + Resources │
└─────────────────┘                  │  Groq LLM calls    │                                │  (server/)         │
                                      └──────────────────┘                                └────────┬──────────┘
                                                │                                                    │
                                                ▼                                                    ▼
                                        PostgreSQL (chat memory /                          PostgreSQL (menu, orders)
                                        conversation checkpoints)
```

- **`server/`** — FastMCP server exposing café tools (menu lookup, place order,
  order status) and resources (shop info) over the MCP `streamable-http`
  transport.
- **`client/`** — FastAPI service running a LangGraph ReAct agent. Connects to
  the MCP server for tools, calls a Groq-hosted LLM for reasoning, and
  persists conversation memory in Postgres.
- **`frontend/`** — React + Vite chat UI that talks to the client's
  `/api/v1/chat` endpoint.

**Quick start** (three terminals, in this order):

```bash
# 1. Server (MCP tools) — needs Postgres running
cd server
uv venv && uv pip install -r requirements.txt
cp .env.example .env   # fill in your DB credentials
uv run python app.py   # → http://localhost:8000/mcp

# 2. Client (chat API) — needs a free Groq API key from console.groq.com/keys
cd client
uv venv && uv pip install -r requirements.txt
cp .env.example .env   # fill in GROQ_API_KEY + DB credentials
uv run python app.py   # → http://localhost:8090

# 3. Frontend (chat UI)
cd frontend
npm install
cp .env.example .env   # VITE_API_URL=http://localhost:8090
npm run dev             # → http://localhost:5173
```

You'll also need a local PostgreSQL instance with a `cafe` database — see
[`server/README.md`](server/README.md) for setup.

## Deploying (free tier)

This repo includes a [`render.yaml`](render.yaml) [Blueprint](https://render.com/docs/blueprint-spec)
that provisions all three services plus a free Postgres database in one go.

1. Push this repo to GitHub.
2. In [Render](https://render.com), click **New → Blueprint** and point it at
   your repo. Render reads `render.yaml` and provisions:
   - `bean-and-brew-db` — free Postgres instance
   - `bean-and-brew-server` — the MCP tools server
   - `bean-and-brew-client` — the chatbot API
   - `bean-and-brew-frontend` — the React chat UI (static site)
3. Render will prompt you for the one secret it can't infer:
   `GROQ_API_KEY` (get a free one at [console.groq.com/keys](https://console.groq.com/keys)).
4. Deploy. Once all three services are live, open the frontend's `.onrender.com`
   URL — that's your shareable demo link.

**Note:** Render's free-tier web services spin down after inactivity and take
~30–60s to wake up on the next request — normal for a free demo, just a
heads-up so a "slow" first message doesn't look broken.

## Tech stack

| Layer      | Tech |
|------------|------|
| Frontend   | React, Vite |
| Chat API   | FastAPI, LangGraph (ReAct agent), LangChain |
| LLM        | Groq (`openai/gpt-oss-120b`) |
| Tool host  | FastMCP (Model Context Protocol, streamable-http) |
| Memory     | PostgreSQL + LangGraph `AsyncPostgresSaver` (checkpointing + summarization) |
| Hosting    | Render (free tier) |

## Project structure

```
.
├── server/       # FastMCP tools + resources server
├── client/       # FastAPI + LangGraph chatbot API
├── frontend/     # React chat UI
└── render.yaml   # one-click deploy config for Render
```


## Security and demo notes

- Never commit real `.env` files, API keys, or database credentials. Use `.env.example` as a template.
- Order item quantities are validated and order plus order-item records are committed in a single database transaction.
- The chat agent is instructed to request customer confirmation before placing an order; review tool-calling behavior before real use.
- The demo has no customer authentication or ownership checks for order IDs. Do not use it for real customer data or production orders without adding authentication, authorization, monitoring, and tests.
- `GET /health` on the client API provides a basic process health check.
