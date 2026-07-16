from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.llm import generate_response
from app.rag import search_knowledge_base
from app.escalation import check_escalation, generate_summary

app = FastAPI(
    title="Support Copilot API",
    version="1.0.0",
    description="AI Customer Support Assistant"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "status": "running",
        "message": "Support Copilot API is running successfully!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    message = request.message.strip()

    if not message:
        return {
            "response": "Please enter a message.",
            "needsHuman": False
        }

    greetings = {
        "hi",
        "hello",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
    }

    if message.lower() in greetings:
        return {
            "response": (
                "👋 Hello! Welcome to LearnFlow Support.\n\n"
                "I'm your AI Support Copilot.\n\n"
                "You can ask me:\n"
                "• Can I download videos?\n"
                "• How do I reset my password?\n"
                "• Can I access courses offline?\n"
                "• Do you offer certificates?"
            ),
            "needsHuman": False
        }

    thanks = {
        "thanks",
        "thank you",
        "thx",
    }

    if message.lower() in thanks:
        return {
            "response": "You're welcome! 😊 Let me know if you need any more help.",
            "needsHuman": False
        }

    escalation = check_escalation(message)

    if escalation["needs_human"]:
        return {
            "response": "Your request has been escalated to a human support agent.",
            "needsHuman": True,
            "summary": generate_summary(
                message,
                escalation["category"]
            )
        }

    context = search_knowledge_base(message)

    answer = generate_response(
        message,
        context
    )

    return {
        "response": answer,
        "needsHuman": False
    }