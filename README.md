# Cafe Order Assistant

A chat assistant for a coffee shop. Customers ask about the menu, opening hours and location, place orders in plain language, and check an order's status by ID. The demo shop is called **Bean & Brew**.

The project has three parts: a React chat UI, a FastAPI service that runs the AI agent, and a separate MCP server that exposes the café's data and actions as tools.

## Features

- **Menu and shop questions.** Prices, availability, location and opening hours come from the MCP server, not from the model's memory.
- **Ordering through conversation.** The assistant summarises the items and quantities and asks for confirmation before placing the order.
- **Order validation and totals.** Item names are matched case-insensitively against the menu, unavailable items are refused, and quantities must be whole numbers from 1 to 100. Each item's tax is added to the total.
- **Order status lookup** by order ID.
- **Conversation memory.** Each chat keeps its history in PostgreSQL. Long chats are summarised automatically so the context stays small.

## Architecture

```
┌──────────────┐   HTTP    ┌────────────────────┐   MCP (streamable-http)   ┌────────────────────┐
│  React chat  │ ────────▶ │  client/           │ ────────────────────────▶ │  server/           │
│  UI          │ ◀──────── │  FastAPI + agent   │ ◀──────────────────────── │  FastMCP           │
│  (frontend/) │           │  Groq LLM          │                           │  tools + resources │
└──────────────┘           └─────────┬──────────┘                           └─────────┬──────────┘
                                     │                                                │
                                     ▼                                                ▼
                           PostgreSQL: chat memory                          PostgreSQL: menu, orders
```

- **`frontend/`** is a React + Vite chat UI that calls the chat API.
- **`client/`** is a FastAPI service. It builds a LangChain agent (running on LangGraph), connects to the MCP server for tools and shop information, calls a Groq-hosted LLM, and saves conversation state in PostgreSQL.
- **`server/`** is a FastMCP server over the `streamable-http` transport. It owns the café database.

### MCP server interface

| Type | Name | What it does |
|---|---|---|
| Tool | `place_order` | Validates the items, calculates the total with tax, and saves the order and its items in one transaction |
| Tool | `check_order_status` | Returns the status of an order by ID |
| Resource | `cafe://menu` | The available menu items and prices |
| Resource | `cafe://shop-info` | Address and opening hours |

On startup the server creates its tables and seeds a sample menu (prices in ₹, 5% tax):

| Item | Price |
|---|---|
| Espresso | 250 |
| Americano | 280 |
| Latte | 300 |
| Cappuccino | 350 |
| Iced Mocha | 380 |

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite |
| Chat API | FastAPI, LangChain agents on LangGraph |
| LLM | Groq (`openai/gpt-oss-120b` by default) |
| Tool server | FastMCP (Model Context Protocol) |
| Database | PostgreSQL, SQLAlchemy |
| Memory | LangGraph `AsyncPostgresSaver` checkpointing, with summarisation middleware |
| Deployment | Render blueprint (`render.yaml`) |

## Prerequisites

- Python 3.11+
- Node.js 20+
- PostgreSQL with a database named `cafe`
- A free [Groq API key](https://console.groq.com/keys)

## Getting started

Run the three services in separate terminals, in this order.

### 1. MCP server (port 8000)

```bash
cd server
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env             # Windows: Copy-Item .env.example .env
python app.py
```

Set your database credentials in `.env` first. The server listens at `http://localhost:8000/mcp`.

### 2. Chat API (port 8090)

```bash
cd client
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

Set `GROQ_API_KEY` and the database credentials in `.env`. The API listens at `http://localhost:8090`.

### 3. Frontend (port 5173)

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Open <http://localhost:5173>. Try: "What's on the menu?", "Where are you located?", "I'd like two cappuccinos", or "What's the status of order `<id>`?"

## Configuration

**`server/.env`**

| Variable | Default | Purpose |
|---|---|---|
| `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | port `5432` | PostgreSQL connection |
| `PORT` | `8000` | Port the MCP server listens on |

**`client/.env`**

| Variable | Default | Purpose |
|---|---|---|
| `GROQ_API_KEY` | required | Groq API key |
| `MODEL_ID` | `openai/gpt-oss-120b` | Groq model used by the agent |
| `MCP_SERVER_URL` | `http://localhost:8000/mcp` | Where the MCP server is running |
| `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | port `5432` | PostgreSQL connection for chat memory |
| `CORS_ORIGINS` | `*` if unset | Comma-separated allowed frontend origins |
| `ENV` | `development` | Set to `production` to disable auto-reload |
| `PORT` | `8090` | Port the chat API listens on |

**`frontend/.env`**

| Variable | Default | Purpose |
|---|---|---|
| `VITE_API_URL` | `http://localhost:8090` | Address of the chat API |

## Chat API

### `POST /api/v1/chat`

```json
{
  "message": "I'd like two cappuccinos",
  "unique_id": "any-id-that-identifies-this-conversation"
}
```

`unique_id` identifies the conversation. Requests with the same ID share the same memory. `message` must be 1 to 4000 characters.

**Response**

```json
{
  "status_code": 200,
  "user_query": "I'd like two cappuccinos",
  "response": "..."
}
```

Invalid requests return `422`. If the agent fails, the API returns an error with a `detail` object containing `error_code`, `error_message` and `user_query`.

### `GET /health`

Returns `{"status": "ok"}`.

## Deploying to Render (free tier)

`render.yaml` defines a free PostgreSQL database and the three services.

1. Push the repository to GitHub.
2. In Render, choose **New → Blueprint** and select the repository.
3. Enter `GROQ_API_KEY` when prompted. It is the only secret that is not filled in automatically.
4. Deploy, then open the frontend service's `.onrender.com` URL.

The blueprint uses fixed service names (`bean-and-brew-server`, `bean-and-brew-client`, `bean-and-brew-frontend`). If you rename a service or Render assigns a different URL, update `MCP_SERVER_URL`, `CORS_ORIGINS` and `VITE_API_URL` in `render.yaml` to match.

Free-tier services sleep after a period of inactivity, so the first message can take 30 to 60 seconds.

## Project structure

```
.
├── client/                    # Chat API
│   ├── agents/                # Agent, system prompt, MCP connection
│   ├── memory/                # PostgreSQL checkpointer
│   ├── routes/ service/       # POST /api/v1/chat
│   └── models/ utils/         # Request/response models, errors
├── server/                    # MCP server
│   ├── tools/                 # place_order, check_order_status
│   ├── resources/             # cafe://menu, cafe://shop-info
│   ├── repository/            # Database access and schema
│   └── migrations/            # Table creation and menu seed data
├── frontend/                  # React chat UI
└── render.yaml                # Render deployment blueprint
```

## Known limitations

- **No authentication.** Anyone who can reach the API can chat and look up any order ID. Do not use it with real customers or payments.
- **Orders stay `confirmed`.** Nothing in the project updates an order's status afterwards.
- **Confirmation is prompt-based.** The assistant is instructed to ask for confirmation before placing an order, but the server does not enforce it.
- **Fixed demo data.** The menu is seeded on first start, and the shop address and hours are written in `server/resources/resource.py`.
- **No automated tests.**
