import os


def exit():
    os._exit(1)


app_tools = [
    {
        "type": "function",
        "function": {
            "name": "exit",
            "description": "Exit the program",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    }
]

available_app_tools = {
    "exit": exit,
}
