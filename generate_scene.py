import os
import re
from datetime import datetime

from dotenv import load_dotenv
from google import genai


# Load environment variables
load_dotenv()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def ask_ai_for_manim_code(user_prompt):
    """
    Sends the user's request to Gemini and returns the raw response.
    """

    system_instruction = """
You are an expert Python developer and Manim animation engineer.

When given a request, generate ONLY valid Python code using the Manim library.

CRITICAL RULES:
- Output ONLY Python code.
- Do NOT include explanations.
- Do NOT include markdown.
- Do NOT include triple backticks.
- Do NOT use Tex() or MathTex().
- Use Text() for all text.
- The output must be a complete Manim scene.
- Include all required imports.
- The code must run without modification.

Example structure:

from manim import *

class ExampleScene(Scene):
    def construct(self):
        text = Text("Hello")
        self.play(Write(text))
        self.wait(2)
"""

    full_prompt = (
        f"{system_instruction}\n\n"
        f"User Request:\n{user_prompt}"
    )

    print("Sending request to Gemini...")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=full_prompt
    )

    return response.text


def extract_python_code(raw_text):
    """
    Extracts Python code from markdown code blocks if present.
    """

    backticks = chr(96) * 3

    pattern = rf"{backticks}(?:python)?\n(.*?)\n{backticks}"

    match = re.search(
        pattern,
        raw_text,
        re.DOTALL
    )

    if match:
        return match.group(1).strip()

    return raw_text.strip()


if __name__ == "__main__":

    print("=" * 60)
    print("AI Animation Generator")
    print("Type an animation idea or type 'quit' to exit.")
    print("=" * 60)

    while True:

        user_request = input("\nEnter animation idea: ")

        if user_request.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break

        if user_request.strip() == "":
            continue

        try:

            raw_response = ask_ai_for_manim_code(
                user_request
            )

            cleaned_code = extract_python_code(
                raw_response
            )

            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            filename = (
                f"animation_{timestamp}.py"
            )

            with open(
                filename,
                "w",
                encoding="utf-8"
            ) as f:
                f.write(cleaned_code)

            print(f"\nSaved: {filename}")

        except Exception as e:
            print(f"\nError: {e}")