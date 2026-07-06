import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
from parsers import args
from prompts import system_prompt
from call_functions import available_functions, call_function

def generate_response(client: OpenAI, messages: list[dict]):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    
    if response.usage is None:
        raise RuntimeError("Response usage metadata is None.")
    return response

def process_response(response, messages: list[dict], verbose: bool=False, i: int=0) -> None:
    if verbose and i == 0:
        prompt_tokens = response.usage.prompt_tokens
        completion_tokens = response.usage.completion_tokens
        print(f"User prompt: {messages[1]['content']}")
        print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {completion_tokens}")
    message = response.choices[0].message
    print(f"Response text: {message.content}")
    for tool_call in message.tool_calls:
        result_message = call_function(tool_call, verbose=verbose)
        if not result_message["content"]:
            raise Exception(f"Function call returned no content")
        if verbose:
            print(f"-> {result_message['content']}")

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable is not set.")
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )
    messages=[
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt,}
    ]

    for i in range(20):
        response = generate_response(client, messages)
        message = response.choices[0].message
        messages.append(message)
        if args.verbose and i == 0:
            prompt_tokens = response.usage.prompt_tokens
            completion_tokens = response.usage.completion_tokens
            print(f"User prompt: {messages[1]['content']}")
            print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {completion_tokens}")
        if message.content:
            print(f"Response text: {message.content}")
        if not message.tool_calls:
            return
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose=args.verbose)
            if not result_message["content"]:
                raise Exception(f"Function call returned no content")
            messages.append(result_message)
            if args.verbose:
                print(f"-> {result_message['content']}")
    print("Error: Maximum number of iterations reached without a final response.")
    sys.exit(status=1)  
    


if __name__ == "__main__":
    main()
