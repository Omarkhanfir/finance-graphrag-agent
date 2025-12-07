from fastapi import FastAPI
from pydantic import BaseModel
from agent import agent_app
from langchain_core.messages import HumanMessage
import uvicorn

app = FastAPI(title="Finance AI Agent")

class QueryRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_agent(request: QueryRequest):
    messages = [HumanMessage(content=request.question)]
    result = agent_app.invoke({"messages": messages})
    return {"answer": result["messages"][-1].content}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)