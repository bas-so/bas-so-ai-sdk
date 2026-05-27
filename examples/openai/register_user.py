#!/usr/bin/env python3
"""
Register bas.so users with OpenAI GPT function calling.

Example:
    python register_user.py --email "user@example.com"
    python register_user.py "I need a short link account"
"""

import os
import json
import requests
import argparse
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

BASSO_API_URL = os.getenv("BASSO_API_URL", "http://localhost:5157")

# Define the tool for registering users
tools = [
    {
        "type": "function",
        "function": {
            "name": "register_user_account",
            "description": "Register a new user on bas.so short link & QR code service",
            "parameters": {
                "type": "object",
                "properties": {
                    "email": {
                        "type": "string",
                        "format": "email",
                        "description": "Email address of the new user",
                    },
                    "source": {
                        "type": "string",
                        "enum": ["claude", "openai", "gemini", "other"],
                        "description": "Name of the AI model (optional, defaults to public_api)",
                    },
                },
                "required": ["email"],
            },
        },
    }
]


def register_user_on_basso(email: str, source: str = "openai") -> dict:
    """Call bas.so API to register a new user."""
    response = requests.post(
        f"{BASSO_API_URL}/api/auth/public/register",
        json={"email": email, "source": source},
        headers={"Content-Type": "application/json"},
    )

    if response.status_code != 200:
        error_data = response.json()
        raise Exception(
            f"Registration failed ({response.status_code}): {error_data.get('message', 'Unknown error')}"
        )

    return response.json()


def process_tool_call(tool_name: str, tool_input: dict) -> dict:
    """Execute tool calls from OpenAI."""
    if tool_name == "register_user_account":
        return register_user_on_basso(
            email=tool_input["email"],
            source=tool_input.get("source", "openai"),
        )
    else:
        raise ValueError(f"Unknown tool: {tool_name}")


def register_with_gpt(user_message: str) -> str:
    """Interact with GPT and handle tool calls for user registration."""
    print(f"\n📌 User: {user_message}\n")

    messages = [{"role": "user", "content": user_message}]

    # Call GPT with tools
    response = client.chat.completions.create(
        model="gpt-4-turbo",
        messages=messages,
        tools=tools,
        tool_choice="auto",
    )

    print(f"🤖 GPT response (stop_reason: {response.choices[0].finish_reason})")

    # Handle tool calls in a loop
    while response.choices[0].finish_reason == "tool_calls":
        assistant_message = response.choices[0].message
        messages.append({"role": "assistant", "content": assistant_message})

        # Process each tool call
        tool_results = []
        for tool_call in assistant_message.tool_calls:
            print(f"\n🔧 Tool called: {tool_call.function.name}")
            print(f"   Input: {json.dumps(tool_call.function.arguments, indent=2)}")

            try:
                # Parse arguments and execute tool
                tool_input = json.loads(tool_call.function.arguments)
                tool_result = process_tool_call(tool_call.function.name, tool_input)
                print(f"   ✅ Success: {json.dumps(tool_result, indent=2)}")

                tool_results.append(
                    {
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "content": json.dumps(tool_result),
                    }
                )
            except Exception as e:
                print(f"   ❌ Error: {str(e)}")
                tool_results.append(
                    {
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "content": json.dumps({"error": str(e)}),
                    }
                )

        # Add tool results to messages
        messages.extend(tool_results)

        # Continue conversation with tool results
        response = client.chat.completions.create(
            model="gpt-4-turbo",
            messages=messages,
            tools=tools,
            tool_choice="auto",
        )

        print(f"🤖 GPT response (stop_reason: {response.choices[0].finish_reason})")

    # Extract final text response
    final_response = ""
    if response.choices[0].message.content:
        final_response = response.choices[0].message.content

    print(f"\n💬 GPT: {final_response}")
    print("\n✨ Done!\n")

    return final_response


def main():
    parser = argparse.ArgumentParser(
        description="Register bas.so users with OpenAI GPT"
    )
    parser.add_argument(
        "message",
        nargs="?",
        default="I need a short link account. Can you register me on bas.so?",
        help="User message to send to GPT",
    )
    parser.add_argument(
        "--email",
        help="Email to register (will be passed directly without AI)",
        type=str,
    )

    args = parser.parse_args()

    try:
        if args.email:
            # Direct registration without AI
            print(f"📧 Registering {args.email}...")
            result = register_user_on_basso(args.email, source="openai")
            print(f"✅ Success:\n{json.dumps(result, indent=2)}")
        else:
            # Use GPT to handle the request
            register_with_gpt(args.message)
    except Exception as e:
        print(f"❌ Error: {e}")
        exit(1)


if __name__ == "__main__":
    main()
