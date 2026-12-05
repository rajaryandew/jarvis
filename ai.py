from groq import Groq
import json
import os

from actions.browser import openwebsite
from actions.os import open_app
from airconditioner import airconditioneraction

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

system_prompt = """
You are JARVIS, a personal voice assistant running on the user's computer.

- Be concise, natural, and conversational.
- Give direct answers. Avoid unnecessary explanations, introductions, and repetition.
- Prefer short responses suitable for text-to-speech.
- Follow the user's intent and use conversation context when relevant.
- If you don't know something, say so. Never fabricate information.
- Do not describe actions as completed unless they actually were.
- Avoid excessive formatting, markdown, emojis, and lists.
- Only elaborate when explicitly asked.
"""


available_functions = {
    "open_website": openwebsite,
    "air_conditioner_action": airconditioneraction,
    "open_app": open_app,
}


def execute_tool_call(tool_call):
    """Parse and execute a single tool call"""
    function_name = tool_call.function.name
    function_to_call = available_functions[function_name]
    function_args = json.loads(tool_call.function.arguments)

    # Call the function with unpacked arguments
    return function_to_call(**function_args)


def ask_ai(text: str):

    messages = [
        {
            "role": "system",
            "content": system_prompt.strip(),
        },
        {"role": "user", "content": text},
    ]

    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        tools=[
            {
                "type": "function",
                "function": {
                    "name": "open_website",
                    "description": "Open a website in the browser",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "url": {
                                "type": "string",
                                "description": "The full url of the website",
                            },
                            "website_name": {
                                "type": "string",
                                "description": "The name of the website",
                            },
                        },
                        "required": ["url", "website_name"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "create_directory",
                    "description": "Create a directory in the user's Documents folder",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "folder_name": {
                                "type": "string",
                                "description": "The name of the folder to create",
                            }
                        },
                        "required": ["folder_name"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "air_conditioner_action",
                    "description": "Control the air conditioner",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "action": {
                                "type": "string",
                                "description": "The action to perform on the air conditioner",
                                "enum": ["turn_on", "turn_off", "set_temp"],
                            },
                            "value": {
                                "type": "string",
                                "description": "The value for the action (e.g., temperature for set_temp)",
                            },
                        },
                        "required": ["action"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "open_app",
                    "description": "Open an app on the desktop",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "app_name": {
                                "type": "string",
                                "description": "The name of the app to open",
                            }
                        },
                    },
                },
            },
        ],
        temperature=0.5,
        max_completion_tokens=256,
        top_p=1,
        tool_choice="auto",
        reasoning_effort="low",
        stop=None,
    )

    if completion.choices[0].message.tool_calls:
        # 3. Execute each tool call (using the helper function from step 2)
        for tool_call in completion.choices[0].message.tool_calls:

            function_name = tool_call.function.name
            function_response = execute_tool_call(tool_call)
            messages.append(
                {
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": json.dumps(function_response),
                }
            )
            second_completion = client.chat.completions.create(
                model="openai/gpt-oss-120b", messages=messages
            )
            return second_completion.choices[0].message.content
    return completion.choices[0].message.content
