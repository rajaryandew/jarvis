import webbrowser


def openwebsite(url: str, website_name: str):
    webbrowser.open(url)
    return {"ok": True, "message": f"Opened {website_name} in the browser"}


browser_tools = [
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
]

available_browser_tools = {
    "open_website": openwebsite,
}
