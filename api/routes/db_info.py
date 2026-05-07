# add temporarily to api/routes/health.py
from sqlalchemy import inspect
from config.db import engine

from fastapi import APIRouter

router = APIRouter(prefix="/db-info", tags=["db-info"])

@router.get("/")
async def db_info():
    inspector = inspect(engine)
    tables = {}
    for table_name in inspector.get_table_names():
        columns = [
            {
                "name": col["name"],
                "type": str(col["type"]),
                "nullable": col["nullable"],
            }
            for col in inspector.get_columns(table_name)
        ]
        tables[table_name] = columns
    return {"tables": tables}