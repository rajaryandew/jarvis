from groq import Groq
import json
import os

from actions.browser import available_browser_tools
from actions.fs import available_fs_tools
from actions.os import available_os_tools
from actions.app import available_app_tools
from airconditioner import airconditioneraction
from consts import system_prompt, tools

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)


available_functions = {
    **available_browser_tools,
    "air_conditioner_action": airconditioneraction,
    **available_os_tools,
    **available_app_tools,
    **available_fs_tools,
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

    for _ in range(5):
        completion = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            tools=tools,
            temperature=0.5,
            max_completion_tokens=256,
            top_p=1,
            tool_choice="auto",
            reasoning_effort="low",
            stop=None,
        )

        if not completion.choices[0].message.tool_calls:
            return completion.choices[0].message.content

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
        continue
    return completion.choices[0].message.content
