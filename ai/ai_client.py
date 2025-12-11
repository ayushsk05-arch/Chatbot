import requests
import os

def ask_ai(prompt):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "AI key missing. Set OPENROUTER_API_KEY first."

    url = "https://openrouter.ai/api/v1/chat/completions"

    body = {
        "model": "deepseek/deepseek-chat",
        "messages": [{"role": "user", "content": prompt}]
    }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=body, headers=headers)
    data = response.json()

    return data["choices"][0]["message"]["content"]
