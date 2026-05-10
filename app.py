from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import anthropic

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    api_key: str
    messages: list
    max_tokens: int = 1500

@app.get("/")
async def root():
    return FileResponse("index.html")

@app.post("/chat")
async def chat(req: ChatRequest):
    client = anthropic.Anthropic(api_key=req.api_key)
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=req.max_tokens,
        messages=req.messages
    )
    return {"text": response.content[0].text}