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

tools = [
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
]
