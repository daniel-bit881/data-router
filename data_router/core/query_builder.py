from typing import List
from data_router.core.models import Pipeline

class QueryBuilder:
    def __init__(self, pipeline: Pipeline):
        self.pipeline = pipeline
    
    def build_query(self) -> str:
        # TO DO: implement query building logic
        return self.pipeline.query