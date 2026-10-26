# Chat API

FastAPI service that runs the LangGraph agent and exposes `POST /api/v1/chat`.

## Local setup

1. Create a virtual environment and install `requirements.txt`.
2. Copy `.env.example` to `.env`.
3. Set `GROQ_API_KEY`, database settings, and `MCP_SERVER_URL`.
4. Start the MCP server first, then run `python app.py`.

The API listens on `PORT` when provided, otherwise port `8090`. A basic health endpoint is available at `/health`.
