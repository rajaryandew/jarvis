import base64
import subprocess


def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


def take_screenshot(path: str):
    subprocess.run(["grim", path], check=True)

    return path
