"""
Script to generate dog profiles for PawsMatch using Google's Gemini API (@google-genai).
Generates 50 dog profiles with id, name, and a 3-line adoption-focused bio in Spanish
using structured JSON output (response_schema).
"""

import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()

DEFAULT_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")


class PetProfile(BaseModel):
    id: int
    name: str
    bio: str


def generate_pets():
    """Generate 50 dog profiles using Gemini API with structured output."""
    api_key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Please set GOOGLE_API_KEY or GEMINI_API_KEY environment variable")
    client = genai.Client(api_key=api_key)

    prompt = """Generate exactly 50 unique dog profiles for an adoption app called PawsMatch.

    Each profile must have:
    - id: a unique integer starting from 1
    - name: a creative dog name
    - bio: a 3-line adoption-focused biography in Spanish that describes the dog's personality,
      what they're looking for in a home, and why someone should adopt them
    """

    response = client.models.generate_content(
        model=DEFAULT_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=list[PetProfile],
        ),
    )

    pets = json.loads(response.text)

    # Save to pets.json
    with open("pets.json", "w", encoding="utf-8") as f:
        json.dump(pets, f, ensure_ascii=False, indent=2)

    print(f"Successfully generated {len(pets)} dog profiles with {DEFAULT_MODEL}!")
    print("Saved to pets.json")

    return pets


if __name__ == "__main__":
    generate_pets()
