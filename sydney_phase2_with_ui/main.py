from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import os

from langgraph_flow import build_graph

app = FastAPI()

templates = Jinja2Templates(directory="templates")

graph = build_graph()


class PostRequest(BaseModel):
    topic: str
    platform: str
    length: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/generate-ui")
async def generate_ui(data: PostRequest):
    try:
        result = graph.invoke({
            "topic": data.topic,
            "platform": data.platform,
            "length": data.length
        })

        return JSONResponse(content={
            "content": result["content"]
        })

    except Exception as e:
        print("ERROR OCCURRED:")
        print(e)
        return JSONResponse(content={"content": "Error generating post."}, status_code=500)
