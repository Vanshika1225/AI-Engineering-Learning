import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"


def llm_ans(prompt):
    message = {"role": "user", "content": prompt}
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages)
    answer = response.choices[0].message.content
    return answer


bad_prompt = """
ROLE:
You are a Support Assistant at a mobile/laptop company
Task:
You have to clasiffy the issue in a category
Constraint:
You have to classify the issue in one of the three categories namely billing, technical , return 
Output Format:
Your answer should be in one word only . The one word should be in one of the categories given in constraint
Example: 
For instance if a user complain says he wants a regfund then the category is return
Fallback:
If the issue is unrelated to any of the comaplaints then the answer should be other
This is a user complaint:
My Girlfriend left me!"""


# bad_prompt = """
# This is a user complaint:
# My Girlfriend left me!
# Classify this
# """

print(llm_ans(bad_prompt))
