from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from settings import settings

DB_URI = (
    f"postgresql://{settings.DB_USER}:"
    f"{settings.DB_PASSWORD}@"
    f"{settings.DB_HOST}:"
    f"{settings.DB_PORT}/"
    f"{settings.DB_NAME}"
)


def get_checkpointer_context():

    return AsyncPostgresSaver.from_conn_string(DB_URI)