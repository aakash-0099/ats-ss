
import ollama
import base64

IMAGE_PATH = "D:/ATS SS/Client Admin SS/Screenshot 2026-11-12 144213.png"

with open(IMAGE_PATH, "rb") as image:
    image_base64 = base64.b64encode(image.read()).decode("utf-8")

response = ollama.generate(
    model="glm-ocr",
    prompt="""
    Analyze this application screenshot.

    Extract:
    1. Screen or module name
    2. All visible field labels
    3. Field types (text, dropdown, date, number, etc.)
    4. Required and optional fields, if indicated
    5. Buttons and their actions
    6. Tables and their columns
    7. Any visible relationships between fields

    Return a structured description in JSON.
    Do not invent information that is not visible.
    Replace actual company names and personal information
    with generic placeholders.
    """,
    images=[image_base64],
    stream=False
)

print(response["response"])
