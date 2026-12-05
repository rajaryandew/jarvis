import webbrowser
from speak import speak

def openwebsite(url: str, website_name: str):
    speak(f"Opening {website_name} in the browser")
    webbrowser.open(url)
    return {"ok": True, "message": f"Opened {website_name} in the browser"}
