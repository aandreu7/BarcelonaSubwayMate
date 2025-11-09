import os
import requests
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv(".env")
API_KEY = os.getenv("PUBLIC_AI_KEY")
API_URL = "https://api.publicai.co/v1/chat/completions"

app = FastAPI()

# ✅ Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/")
async def root(request: Request):
    try:
        body = await request.json()
        user_prompt = body.get("prompt", "")

        # Log the user's prompt
        print(user_prompt)
        with open("chat_log.txt", "a") as f:
            f.write(f"{user_prompt}\n")

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": "swiss-ai/apertus-70b-instruct",
            "messages": [{"role": "user", "content": user_prompt}],
            "max_tokens": 500,
        }

        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
    except Exception as e:
        return {"error": str(e)}
