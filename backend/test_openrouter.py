import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY is not set")


client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
)


response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": "Say exactly: OpenRouter connection successful!",
        }
    ],
)


print(response.choices[0].message.content)