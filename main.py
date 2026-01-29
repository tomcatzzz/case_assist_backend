# main.py
from pydantic import BaseModel
from fastapi import FastAPI
from dotenv import load_dotenv
from prompts import prompt_content
load_dotenv()

from graph import build_graph

app = FastAPI()
graph = build_graph()

class ChatRequest(BaseModel):
    prompt: str
    dataframe: str | None = None

@app.post("/chat")
def chat(req: ChatRequest):
    messages = [
        {
            "role": "system",
            "content": prompt_content
        }
    ]

    if req.dataframe:
        messages.append({
            "role": "system",
            "content": f"""
Here is a dataframe sample:

{req.dataframe}

Only answer using this data.
"""
        })

    messages.append({
        "role": "user",
        "content": req.prompt
    })

    state = {"messages": messages}
    result = graph.invoke(state)

    return {"response": result["response"]}
