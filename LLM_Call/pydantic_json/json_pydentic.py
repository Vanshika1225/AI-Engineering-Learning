import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"
role="user"

from pydantic import BaseModel


class Ticket(BaseModel):
    name: str
    city: str
    issue: str


schema = Ticket.model_json_schema()
response_format = {
    "type": "json_object",
}
system_prompt = f"""Extract the personal information from the ticket strictly based on this schema And give json output {schema}"""

message_system = {"role": "system", "content": system_prompt}
text = (
    "Hello my name is vanshika i have bought iphone but its not working i live in delhi"
)
prompt = f"""
This is a customer ticket please extract personal information for this {text}
"""
message = {"role": role, "content": prompt}

messages = [message_system, message]
response = client.chat.completions.create(
    model=model, messages=messages, response_format=response_format
)

answer = response.choices[0].message.content
print(answer)

import json

data_file = json.loads(answer)
ticket = Ticket(**data_file)

print("\n-------------------------------------------\n")
print(ticket.name)
print(ticket.issue)
print(ticket.city)
