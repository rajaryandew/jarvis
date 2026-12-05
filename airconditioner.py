import subprocess
from gtts.tts import json
from speak import speak, speak_async

ac_id = None
devices = json.loads(
    subprocess.run(
        ["smartthings", "devices", "--json"], capture_output=True, text=True
    ).stdout
)

for device in devices:
    if device["label"] == "Room air conditioner":
        ac_id = device["deviceId"]
print(ac_id)


def createbody(capability: str, command: str, arguments: str = ""):
    return {
        "commands": [
            {
                "component": "main",
                "capability": capability,
                "command": command,
                **({"arguments": [arguments]} if arguments else {}),
            }
        ]
    }


def airconditioneraction(action: str, value: str = None):
    if action == "turn_on":
        speak_async("Turning on the AC")
        subprocess.run(["smartthings", "devices:commands", ac_id, "switch:on"])
        return {"ok": True, "message": "Turned on the AC"}
    elif action == "turn_off":
        speak_async("Turning off the AC")
        subprocess.run(["smartthings", "devices:commands", ac_id, "switch:off"])
        return {"ok": True, "message": "Turned off the AC"}
    elif action.startswith("set_temp"):
        if (int(value) < 16) or (int(value) > 30):
            speak("Invalid temperature provided")
            return
        subprocess.run(
            [
                "smartthings",
                "devices:commands",
                ac_id,
                f"thermostatCoolingSetpoint:setCoolingSetpoint({int(value)})",
            ]
        )
        speak_async(f"Setting the temperature to {value}")
        return {"ok": True, "message": f"Set the temperature to {value}"}
