# MCP Café Server

FastMCP server exposing café menu resources, order placement, and order-status tools.

## Local setup

1. Create a PostgreSQL database named `cafe` (or configure another name).
2. Copy `.env.example` to `.env` and set the database credentials.
3. Install `requirements.txt`.
4. Run `python app.py`. The server listens on `PORT` when provided, otherwise port `8000`.

The server creates its tables and seeds sample menu data at startup. Sample shop details and menu data are for demonstration only.
