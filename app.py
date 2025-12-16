from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from typing import Any


from main import run_workflow_sync


app = FastAPI(title='LangGraph Multi-Agent Research Assistant')


class QueryRequest(BaseModel):
    query: str




@app.post('/run-workflow')
def run_workflow(req: QueryRequest):
    if not req.query:
        raise HTTPException(status_code=400, detail='query required')
    result = run_workflow_sync(req.query)
    return result




if __name__ == '__main__':
    uvicorn.run('app:app', host='0.0.0.0', port=8000, reload=True)