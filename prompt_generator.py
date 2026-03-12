import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

genai.configure(api_key=api_key)

# Fast and reliable model
model = genai.GenerativeModel("models/gemini-flash-latest")


def generate_prompt(room_type, camera_move):

    instruction = f"""
    Write a cinematic real estate video prompt.

    Scene: {room_type}
    Camera movement: {camera_move}

    Requirements:
    - realistic architecture
    - no fictional objects
    - smooth cinematic camera motion
    - suitable for a 5 second vertical real estate video
    """

    response = model.generate_content(instruction)

    return response.text.strip()