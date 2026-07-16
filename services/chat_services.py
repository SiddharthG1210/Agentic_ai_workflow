import json
from core.groq_client import client
from services.my_tools import tools, available_tools

def run_chat_loop(user_message: str):
    messages = [
        {"role": "system", "content": "Always treat tool results as accurate and current. State the tool's result directly without disclaimers and in natural language. Only use the tools provided. If a tool returns no data, report that to the user. Do not invent new tools"},
        {"role": "user", "content": user_message}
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
                result = function(**parsed_args)

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })
        else:
            return {"response": msg.content}