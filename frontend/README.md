# Bean & Brew — Chat UI

A React + Vite chat interface for the Bean & Brew café assistant. Talks to
the [client](../client) chatbot API.

## Setup

```bash
npm install
cp .env.example .env
```

Set `VITE_API_URL` in `.env` to wherever the [client](../client) API is
running (defaults to `http://localhost:8090` if unset).

## Run

```bash
npm run dev
```

Opens at `http://localhost:5173`. Make sure the client API is running first.

## Build for production

```bash
npm run build
```

Outputs static files to `dist/`, ready to deploy to any static host
(Render Static Site, Netlify, Vercel, etc).

## Environment variables

| Variable       | Description                          |
|----------------|----------------------------------------|
| `VITE_API_URL` | Base URL of the chatbot API (client)   |
