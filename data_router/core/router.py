from fastapi import APIRouter
from typing import Dict

class DataRouter:
    def __init__(self):
        self.router = APIRouter(prefix='/data')
    def get_router(self) -> APIRouter:
        return self.router