
import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="LearnMind AI",
    description="A self-learning AI assistant",
    version="1.0.0"
)

HF_TOKEN = os.getenv("HF_TOKEN")
MODEL = "Qwen/Qwen2.5-7B-Instruct"

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "app": "LearnMind AI",
        "status": "online",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat")
async def chat(request: ChatRequest):
    if not HF_TOKEN:
        raise HTTPException(
            status_code=503,
            detail="HF_TOKEN is not configured"
        )

    url = (
        "https://router.huggingface.co/v1/"
        "chat/completions"
    )

    headers = {
        "Authorization": f"Bearer {HF_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": request.message
            }
        ],
        "max_tokens": 500
    }

    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                url,
                headers=headers,
                json=payload
            )

        if response.status_code != 200:
            raise HTTPException(
                status_code=502,
                detail="AI provider error: "
                + response.text[:500]
            )

        data = response.json()
        answer = data["choices"][0]["message"]["content"]

        return {
            "answer": answer,
            "model": MODEL
        }

    except httpx.HTTPError:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to AI provider"
        )
      
