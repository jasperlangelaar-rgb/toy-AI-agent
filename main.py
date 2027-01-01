import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompt import system_prompt
from call_functions import available_functions, call_function
import json
import sys


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY environment variable is not set.")


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

# Now we can access `args.user_prompt`

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)
# create messages once, BEFORE the loop (keep your existing version)
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

for _ in range(20):
    response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions,
    )

    message = response.choices[0].message
    messages.append(message)              # the assistant's turn

    if not message.tool_calls:
        print("Final response:")
        print(message.content)
        break

    for tool_call in message.tool_calls:
        result_message = call_function(tool_call, args.verbose)

        if not result_message.get("content"):
            raise RuntimeError(f"Empty result from {tool_call.function.name}")

        if args.verbose:
            print(f"-> {result_message['content']}")

        messages.append(result_message)   # one per tool call
else:
    print("Error: reached 20 iterations without a final response")
    sys.exit(1)