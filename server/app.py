from fastmcp import FastMCP
from routes.mcp_route import router
from contextlib import asynccontextmanager
from migrations.create_tables import run_migration
from fastapi.middleware.cors import CORSMiddleware
import os


@asynccontextmanager
async def lifespan(app: FastMCP):
    run_migration()
    yield


mcp = FastMCP(
    "cafe-tools-server",
    lifespan=lifespan)


mcp.mount(router)

if __name__ == "__main__":
    mcp.run( transport="streamable-http", host="0.0.0.0", port=int(os.getenv("PORT", 8000)), ) 