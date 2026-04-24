from groq import Groq
import os
from dotenv import load_dotenv

# load .env file
load_dotenv()

# get key from environment
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def summarize(text):

    prompt = f"""
Convert this transcript into:

1. Organized Notes
2. Important Timestamps
3. Key Points
4. Action Items

Transcript:
{text}
"""

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return completion.choices[0].message.content