from my_tools import tools, available_tools
from groq import Groq
import os
import json
from dotenv import load_dotenv
groq_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key = groq_key)

from fastapi import FastAPI
app = FastAPI()

from pydantic import BaseModel
class ChatRequest(BaseModel):
    message: str

# in the line above this we created a class that checks if the received "message" which will be one of the attribute of json request is actually a string
# basically that whole "request" is a json but one attribute of that json request , the "message" is a string and must be a string , so we used pydantic to check that for us before the request is even executed
# the line below sends that json request to the model but before the model receives the request , pydantic does its job
# Pydantic validates as the object is constructed, and if message weren't a string (say, someone sent a number), it would reject the request before your function code even runs.

@app.post("/chat")
def chat(request: ChatRequest):
    messages = [
        {"role": "system","content": "Always treat tool results as accurate and current. State the tool's result directly without disclaimers and in natural language. Only use the tools provided. If a tool returns no data, report that to the user. Do not invent new tools"},
        {"role":"user", "content":request.message}
    ]

    while True:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            tools=tools
        )
        msg = response.choices[0].message
        if msg.tool_calls:
            messages.append(msg)
            for tool_call in msg.tool_calls:
                tool_name = tool_call.function.name
                parsed_args = json.loads(tool_call.function.arguments)
                function = available_tools[tool_name]
                print(tool_name, parsed_args)
                result = function(**parsed_args)
                

                messages.append({
                    "role":"tool",
                    "tool_call_id":tool_call.id,
                    "content":result

                })
            
        else:
            return {"response": msg.content}

            





    



