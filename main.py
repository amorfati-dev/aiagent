import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

from functions.call_function import available_functions, call_function
from prompts import system_prompt

MAX_ITERATIONS = 20


def get_client() -> OpenAI:
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("OPENROUTER_API_KEY key is not set")
    return OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    client = get_client()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    for _ in range(MAX_ITERATIONS):
        response = client.chat.completions.create(
            model="nvidia/nemotron-3.5-super-vl:free",
            messages=messages,
            temperature=0,
            tools=available_functions,
        )
        if response.usage is None:
            raise RuntimeError("failed api request")

        if args.verbose:
            print("Prompt tokens:", response.usage.prompt_tokens)
            print("Response tokens:", response.usage.completion_tokens)

        message = response.choices[0].message

        # Keep the model's turn (including its tool calls) in the conversation,
        # so the next call sees what it asked for.
        messages.append(message.model_dump(exclude_none=True))

        if not message.tool_calls:
            print("Final response:")
            print(message.content)
            return

        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose=args.verbose)
            if not result_message.get("content"):
                raise RuntimeError(
                    f"Function {tool_call.function.name} returned no content"
                )
            if args.verbose:
                print(f"-> {result_message['content']}")
            # Feed the tool result back so the model can iterate on it.
            messages.append(result_message)

    print(f"Error: reached maximum of {MAX_ITERATIONS} iterations without a final response")
    sys.exit(1)


if __name__ == "__main__":
    main()
