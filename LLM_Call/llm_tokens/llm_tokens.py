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
role = "user"
prompt1 = "Hi P1"
prompt2 = "Explain time travel in detail but under 100 words"
prompt3 = "Write a 1000 word eassay on Machine Learning"

prompts = [prompt1, prompt2, prompt3]
for prompt in prompts:
    message = {
        "role": role,
        "content": prompt,
    }
    messages = [message]
    response = client.chat.completions.create(
        model=model, messages=messages, max_tokens=100
    )
    usage = response.usage
    print(
        f"Prompt:{prompt}->your tokens: {usage.prompt_tokens} completion token: {usage.completion_tokens} total tokens: {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason} "
    )

# prompt="Do you know striver (Raj)"

# response=client.chat.completions.create(model=model,messages=messages)

# print(response)

# print("######################################")

# answer=response.choices[0].message.content
# print(answer)
