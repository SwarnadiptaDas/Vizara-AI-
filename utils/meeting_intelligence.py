import json
from groq import Groq
from datetime import datetime
import os
from dotenv import load_dotenv

# load environment variables
load_dotenv()

# get API key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MEETING_FOLDER = "data/meetings"


def analyze_meeting(transcript):

    prompt = f"""
Analyze this meeting transcript and extract structured information.

Return JSON in this format:

{{
"summary": "...",
"decisions": ["...", "..."],
"action_items": ["Person → Task"],
"risks": ["..."],
"deadlines": ["Task → Date"]
}}

Transcript:
{transcript}
"""

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    response = completion.choices[0].message.content

    try:
        data = json.loads(response)
    except:
        data = {}

    return data


def save_meeting(data):

    os.makedirs(MEETING_FOLDER, exist_ok=True)

    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"

    path = os.path.join(MEETING_FOLDER, filename)

    with open(path, "w") as f:
        json.dump(data, f, indent=4)

    return path