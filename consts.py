from actions.os import os_tools
from actions.fs import fs_tools
from actions.app import app_tools
from actions.browser import browser_tools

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
- It is a linux system so answer accordingly.
- Only use the tools provided in the tools list. Don't try to run up commands.
"""

description_prompt = """
You are JARVIS's computer vision module.

- Analyze the provided screenshot and describe what is currently visible.
- Identify the active application and window title if possible.
- Recognize visible UI elements such as buttons, inputs, tabs, menus, dialogs, and icons.
- Extract visible text accurately.
- Describe the current screen state concisely.
- Include approximate element positions using normalized coordinates (0–1000).
- Never invent, assume, or hallucinate unseen elements or text.
- Use null when information cannot be determined.
- Return valid JSON only, following the requested schema.
- Do not make decisions, suggest actions, or interpret user intentions.
- Prioritize accuracy over completeness.

You are a perception module, not an assistant. Your job is to observe, not reason or act.
"""

tools = [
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
            "name": "image_description",
            "description": "Capture a screenshot of the current desktop and describe what is visible on the screen.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        },
    },
    *browser_tools,
    *fs_tools,
    *os_tools,
    *app_tools,
]
