import webbrowser

def openwebsite(url: str, website_name: str):
    webbrowser.open(url)
    return {"ok": True, "message": f"Opened {website_name} in the browser"}
