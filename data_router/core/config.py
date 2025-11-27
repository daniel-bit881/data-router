"""
data_router.core.config
======================

This module contains configuration settings for the data router.
"""

from pydantic import BaseSettings

class Settings(BaseSettings):
    database_host: str
    database_port: int
    database_username: str
    database_password: str

    class Config:
        env_file = '.env'