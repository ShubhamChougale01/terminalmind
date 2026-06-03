import os
from groq import Groq


class Claude:
    def __init__(self, model: str):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.model = model

    def add_user_message(self, messages: list, message):
        user_message = {
            "role": "user",
            "content": message,
        }
        messages.append(user_message)

    def add_assistant_message(self, messages: list, message):
        msg = message.choices[0].message
        assistant_msg = {"role": "assistant", "content": msg.content or ""}
        if msg.tool_calls:
            assistant_msg["tool_calls"] = [
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {"name": tc.function.name, "arguments": tc.function.arguments},
                }
                for tc in msg.tool_calls
            ]
        messages.append(assistant_msg)

    def text_from_message(self, message):
        return message.choices[0].message.content or ""

    def chat(
        self,
        messages,
        system=None,
        temperature=1.0,
        tools=None,
        max_history: int = 20,
    ):
        trimmed = list(messages[-max_history:])
        groq_messages = trimmed
        if system:
            groq_messages = [{"role": "system", "content": system}, *trimmed]

        params = {
            "model": self.model,
            "messages": groq_messages,
            "max_tokens": 1024,
            "temperature": temperature,
        }
        if tools:
            params["tools"] = tools

        return self.client.chat.completions.create(**params)
