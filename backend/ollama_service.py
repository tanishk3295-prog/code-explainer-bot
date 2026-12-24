import json
from urllib.request import Request, urlopen

MODEL_NAME = "qwen2.5-coder:1.5b"
OLLAMA_URL = "http://localhost:11434/api/generate"


def explain_code(code: str):
    prompt = f"""
    Explain the following code in simple English.
    Explain its purpose and working step by step.
    Do not invent functionality that is not present.

    Code:
    {code}
    """

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    request = Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urlopen(request, timeout=180) as response:
        result = json.load(response)

    return result["response"]