from pydantic import BaseModel

class Pipeline(BaseModel):
    id: int
    name: str
    description: str
    query: str

class DataPipeline(BaseModel):
    pipeline_id: int
    data: str