from setuptools import setup, find_packages

setup(
	name='data-router',
	version='1.0',
	packages=find_packages(),
	install_requires=['fastapi', 'uvicorn', 'docker', 'psycopg2', 'sqlalchemy']
)