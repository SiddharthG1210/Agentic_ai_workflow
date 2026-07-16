
from core.groq_client import client

from schemas.chat import ChatRequest

from services.chat_services import run_chat_loop

from fastapi import FastAPI
app = FastAPI()



@app.post("/chat")
def chat(request: ChatRequest):
    return run_chat_loop(request.message)

            





    



