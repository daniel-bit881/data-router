import os

class Config:
    DATABASE_HOST = os.environ.get('DATABASE_HOST')
    DATABASE_PORT = os.environ.get('DATABASE_PORT')
    DATABASE_NAME = os.environ.get('DATABASE_NAME')
    DATABASE_USER = os.environ.get('DATABASE_USER')
    DATABASE_PASSWORD = os.environ.get('DATABASE_PASSWORD')

class PipelineConfig:
    MAX PIPELINE_NAME_LENGTH = 255
    MAX_PIPELINE_DESCRIPTION_LENGTH = 500