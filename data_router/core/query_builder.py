from typing import List
from data_router.core.config import DB_CONFIG


class QueryBuilder:
    def __init__(self, table_name: str):
        self.table_name = table_name
        self.columns = []
        self.conditions = []

    def select(self, columns: List[str]) -> 'QueryBuilder':
        self.columns = columns
        return self

    def where(self, condition: str) -> 'QueryBuilder':
        self.conditions.append(condition)
        return self

    def build(self) -> str:
        query = f'SELECT {", ".join(self.columns)} FROM {self.table_name}'
        if self.conditions:
            conditions_str = ' AND '.join(self.conditions)
            query += f' WHERE {conditions_str}'
        return query
