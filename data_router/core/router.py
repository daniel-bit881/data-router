from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from pydantic import BaseModel
from typing import List
from data_router.core.query_builder import QueryBuilder
from data_router.core.models import DataModel


class DataRequest(BaseModel):
    query: str
    params: dict


class DataResponse(BaseModel):
    data: List[dict]
    error: str = None


data_router = APIRouter(
    prefix='/data',
    tags=['data'],
)


def get_db():
    # todo: move to a separate module or use a Context Manager
    # for now, assume it's defined elsewhere
    pass

@data_router.post('/query')
async def query_data(request: DataRequest):
    try:
        query_builder = QueryBuilder()
        query = query_builder.build_query(request.query, request.params)
        # todo: execute query and return results
        return JSONResponse(content={'data': []}, media_type='application/json')
    except Exception as e:
        return JSONResponse(content={'error': str(e)}, media_type='application/json', status_code=400)