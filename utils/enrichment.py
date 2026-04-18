import requests
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def enrich_lead(lead):
    url = "https://api.openai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
    Analyze this lead and determine if it's high value.

    Lead:
    Name: {lead['name']}
    Email: {lead['email']}
    Company: {lead['company']}

    Return:
    - Lead quality (High / Medium / Low)
    - Reason
    """

    data = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        return {
            "lead": lead,
            "analysis": response.json()["choices"][0]["message"]["content"]
        }
    else:
        return {"error": "Failed to process lead"}