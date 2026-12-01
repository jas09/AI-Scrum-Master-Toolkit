import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3.5:9b"


def generate_response(prompt: str) -> str:
    payload = {"model": MODEL_NAME,"messages": [{"role": "user","content": prompt}],"stream": False}
    response = requests.post(OLLAMA_URL,json=payload,timeout=6000)
    response.raise_for_status()
    result = response.json()
    return result["message"]["content"]