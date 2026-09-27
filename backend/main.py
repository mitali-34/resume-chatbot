from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from src.rag import ask_resume

app = FastAPI()


# React frontend will run on port 5173
origins = [
    "http://localhost:5173",
    "http://56.228.41.103:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Question(BaseModel):
    question: str




@app.get("/")
def home():
    return {
        "message": "Resume Chatbot API is running"
    }

@app.post("/ask")
def ask_question(data: Question):

    answer = ask_resume(data.question)

    return {
        "question": data.question,
        "answer": answer
    }