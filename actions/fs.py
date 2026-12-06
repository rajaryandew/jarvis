from pathlib import Path
import subprocess


def get_home_dir():
    return str(Path.home())


def open_path(uri: str):
    path = Path(uri)
    if path.exists():
        if path.is_dir():
            subprocess.Popen(["xdg-open", str(path)])
            return {"ok": True, "message": f"{uri} was successfully opened"}
        elif path.is_file():
            subprocess.Popen(["xdg-open", str(path)])
            return {"ok": True, "message": f"{uri} was successfully opened"}
    else:
        return {"ok": False, "message": f"{uri} does not exist"}


fs_tools = [
    {
        "type": "function",
        "function": {
            "name": "get_home_dir",
            "description": "Get the home directory",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "open_path",
            "description": "Open a file or directory in the default application",
            "parameters": {
                "type": "object",
                "properties": {
                    "uri": {
                        "type": "string",
                        "description": "The path to the file or directory to open",
                    },
                },
                "required": ["uri"],
                "additionalProperties": False,
            },
        },
    },
]
