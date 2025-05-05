from fastapi import APIRouter
from data_router.core.config import DB_CONFIG
from data_router.core.query_builder import QueryBuilder


core_router = APIRouter()

@core_router.get('/query/{table_name}')
async def get_query(table_name: str):
    query_builder = QueryBuilder(table_name)
    query = query_builder.select(['*']).build()
    # todo: execute query and return results
    return {'query': query}
