from email.mime import message
import json
import os
import argparse
import time

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

#for i, tool in enumerate(available_functions):
    #print(f"Index: {i}, Type: {type(tool)}")
    #print(tool)

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY not found. Check your .env file.")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

    
def main():


    for iteration in range(20):
        print(f"\n--- Iteration {iteration + 1}/20 ---")
        
        time.sleep(4)  # Sleep for 4 seconds before making the next request
        
        for attempt in range(3):
            try:
                response = client.chat.completions.create(
                    model="openrouter/free",
                    messages=messages,
                    tools=available_functions,
                )
                break

            except RateLimitError:
                print("Rate limit reached. Waiting 60 seconds...")
                time.sleep(60)

        else:
            print("Maximum API retries reached.")
            return

        
        if response.usage is None:
            raise RuntimeError("Response usage is None.")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        message = response.choices[0].message

        if args.verbose:
            print(f"Model: {response.model}")
            print(f"Finish reason: {response.choices[0].finish_reason}")
            print(f"Assistant content: {message.content}")
            print(f"Tool calls: {message.tool_calls}")

        # Add the model's response to the conversation
        messages.append(message)

        print(f"Number of tool calls: {len(message.tool_calls or [])}")

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(
                    tool_call,
                    verbose=args.verbose
                )

                if "content" not in result_message:
                    raise RuntimeError(
                        "Result message does not contain 'content'."
                    )

                # Add the function result to the conversation
                messages.append(result_message)

                if args.verbose:
                    print(f"-> {result_message['content']}")

        else:
            if message.content:
                print(message.content)
            else:
                print("Model returned an empty response.")

            return

    

    raise RuntimeError("Maximum iterations reached.")



if __name__ == "__main__":
    main()
