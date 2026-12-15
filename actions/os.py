import gi

gi.require_version("Gio", "2.0")
from gi.repository import Gio


def get_apps():
    apps = Gio.AppInfo.get_all()

    return [
        {
            "name": app.get_display_name(),
            "command": app.get_executable(),
            "display_name": app.get_display_name(),
            "app": app,
        }
        for app in apps
    ]


def open_app(app_name: str):
    apps = get_apps()

    for app in apps:
        print(app["name"])
        print(app_name)
        if (
            app_name.lower() in app["name"].lower()
            or app["name"].lower() in app_name.lower()
        ):
            print(app)
            app["app"].launch([], None)
            return {"ok": True, "message": f"{app_name} was successfully opened"}
    return {"ok": False, "message": "App was not available"}


os_tools = [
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

available_os_tools = {
    "open_app": open_app,
}
