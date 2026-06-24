from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
# from openai import OpenAI
from anthropic import Anthropic
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# CORS so the frontend can talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# OpenAI client (direct api.openai.com)
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Claude via Azure API Management gateway (subscription-key auth, same as curl)
AZURE_APIM_BASE_URL = os.getenv("ANTHROPIC_BASE_URL")
AZURE_APIM_SUBSCRIPTION_KEY = os.getenv("AZURE_APIM_SUBSCRIPTION_KEY")

client = Anthropic(
    base_url=AZURE_APIM_BASE_URL,
    api_key="unused",  # SDK requires a value; Azure APIM auth uses subscription-key below
    default_query={"subscription-key": AZURE_APIM_SUBSCRIPTION_KEY},
)

DEFAULT_MODEL = "claude-sonnet-4-6"
DEFAULT_MAX_TOKENS = 1024

class ChatRequest(BaseModel):
    message: str



def call_claude(user_message: str) -> str:
    if not AZURE_APIM_SUBSCRIPTION_KEY:
        raise HTTPException(
            status_code=500,
            detail="AZURE_APIM_SUBSCRIPTION_KEY not configured"
        )

    try:
        response = client.messages.create(
            model=DEFAULT_MODEL,
            max_tokens=DEFAULT_MAX_TOKENS,
            system="You are a supportive mental coach.",
            messages=[{"role": "user", "content": user_message}],
        )

        # Safely extract text from Claude response blocks
        text_parts = []
        for block in response.content:
            if hasattr(block, "text"):
                text_parts.append(block.text)

        reply = "".join(text_parts).strip()

        if not reply:
            raise HTTPException(
                status_code=500,
                detail="Claude API returned an empty response"
            )

        return reply

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error calling Claude API: {str(e)}"
        )


@app.get("/")
def root():
    return {"status": "ok"}



@app.get("/api/chat")
def chat_help():
    return {
        "message": "This endpoint expects a POST request with JSON body.",
        "example_request": {
            "method": "POST",
            "url": "/api/chat",
            "json": {
                "message": "Hello"
            }
        }
    }


@app.post("/api/chat")
def chat(request: ChatRequest):
    # if not os.getenv("OPENAI_API_KEY"):
    #     raise HTTPException(status_code=500, detail="OPENAI_API_KEY not configured")

    if not AZURE_APIM_SUBSCRIPTION_KEY:
        raise HTTPException(status_code=500, detail="AZURE_APIM_SUBSCRIPTION_KEY not configured")

    try:
        user_message = request.message

        # OpenAI chat completion
        # response = client.chat.completions.create(
        #     model="gpt-5",
        #     messages=[
        #         {"role": "system", "content": "You are a supportive mental coach."},
        #         {"role": "user", "content": user_message}
        #     ]
        # )
        # return {"reply": response.choices[0].message.content}

        response = client.messages.create(
            model=DEFAULT_MODEL,
            max_tokens=DEFAULT_MAX_TOKENS,
            system="You are a supportive mental coach.",
            messages=[{"role": "user", "content": user_message}],
        )
        return {"reply": response.content[0].text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calling Claude API: {str(e)}")
