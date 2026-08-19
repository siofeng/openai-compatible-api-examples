import os

import requests


def required(name: str) -> str:
    value = os.getenv(name)
    if not value or value.startswith("replace-"):
        raise RuntimeError(f"Set {name} before running this example")
    return value


base_url = required("ANTHROPIC_BASE_URL").rstrip("/")
response = requests.post(
    f"{base_url}/v1/messages",
    headers={
        "x-api-key": required("ANTHROPIC_API_KEY"),
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    },
    json={
        "model": required("ANTHROPIC_MODEL"),
        "max_tokens": 256,
        "messages": [
            {"role": "user", "content": "Explain API gateways in one sentence."}
        ],
    },
    timeout=60,
)
response.raise_for_status()
data = response.json()
print("".join(block.get("text", "") for block in data.get("content", [])))
