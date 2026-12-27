import os
import re
import json
from time import sleep
from dotenv import load_dotenv
from groq import Groq, BadRequestError

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API key kaha hai")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"


def get_product_price(product):
    product = product.lower()
    if product == "iphone 17":
        return 1000
    elif product == "iphone 15":
        return 500
    else:
        return 0


def calculator(expression):
    # if not re.fullmatch(r"[\d\s+\-*/().]+", expression) or "**" in expression:
    #     return "Logic error"
    try:
        return eval(expression)
    except Exception:
        return "Logic error"


tools = {"get_product_price": get_product_price, "calculator": calculator}

system_prompt = """
You are a shopping assistant.

You have NO function-calling ability. Never emit a tool call or JSON.
Reply only in plain text. My program reads your "Action:" line.

Available actions:
get_product_price(product)
calculator(expression)

Examples:
Action: get_product_price("iPhone 17")
Action: calculator("5000 - 1000")

Rules:
1. Write ONLY ONE Action, then STOP.
2. Never guess a result. Wait for the Observation.
3. When the task is complete, give the Final Answer.
4. Always use calculator for any arithmetic. Never calculate yourself.

Format:
Thought: what you need to do
Action: tool_name("argument")

When finished:
Final Answer: your answer
"""


def get_answer(messages):
    try:
        response = client.chat.completions.create(
            model=model, messages=messages, temperature=0
        )
        return response.choices[0].message.content or ""
    except BadRequestError as e:
        try:
            call = json.loads(e.body["error"]["failed_generation"])
            name = call.get("name")
            args = call.get("arguments", {})

            if "Final Answer" in args:
                return f"Final Answer: {args['Final Answer']}"
            if "Action" in args:
                return f"Action: {args['Action']}"

            # {"action": "calculator", "arguments": "5000 - 1000"}
            if "action" in args:
                name, args = args["action"], args.get("arguments", "")

            # {"name": "calculator", "arguments": {"expression": "..."}}
            if name in tools:
                value = next(iter(args.values())) if isinstance(args, dict) else args
                return f'Action: {name}("{value}")'
        except (KeyError, TypeError, ValueError, AttributeError, StopIteration):
            pass
        raise e


def run_agent(question):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ]

    for step in range(5):
        print("\n================")
        print("STEP:=", step + 1)
        print("==================")

        answer = get_answer(messages)
        print(answer)
        messages.append({"role": "assistant", "content": answer})

        match = re.search(r"Action:\s*(\w+)\((.*)\)", answer)

        if match:
            tool_name = match.group(1)
            tool_input = match.group(2).strip().strip("\"'")

            if tool_name in tools:
                observation = tools[tool_name](tool_input)
            else:
                observation = "Tool Not Found"

            print("Observation: ", observation)
            messages.append(
                {"role": "user", "content": "Observation: " + str(observation)}
            )
            sleep(5)

        elif "Final Answer:" in answer:
            break

        else:
            messages.append(
                {"role": "user", "content": "Use the Action or Final Answer format."}
            )


prompt = """
I have 5000 rupees. what is the price of the iphone 17?
and how much money will I have left
"""

run_agent(prompt)
