import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.interactions.create(
    model=os.getenv("GEMINI_MODEL"),
    input="Explain Python in two simple sentences."
)

print(response.output_text)