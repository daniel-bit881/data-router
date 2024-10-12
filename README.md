# data-router
A fastapi-based data pipeline manager with postgres storage and docker deployment.

## Installation
First, create a new virtual environment and activate it. Then, install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage
To run the app, use the following command:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Visit http://localhost:8000/docs to view the API documentation.