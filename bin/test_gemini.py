import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

TEST_MODEL = "gemini-3.5-flash-lite"

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
interaction = client.interactions.create(
    model=TEST_MODEL,
    input="what is 2 plus 2",
)

print(type(interaction))
print(interaction)

print(interaction.output_text)
