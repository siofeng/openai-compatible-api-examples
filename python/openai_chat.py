import os

from openai import OpenAI


def required(name: str) -> str:
    value = os.getenv(name)
    if not value or value.startswith("replace-"):
        raise RuntimeError(f"Set {name} before running this example")
    return value


client = OpenAI(
    api_key=required("OPENAI_API_KEY"),
    base_url=required("OPENAI_BASE_URL"),
    timeout=60.0,
)

stream = client.chat.completions.create(
    model=required("OPENAI_MODEL"),
    messages=[{"role": "user", "content": "Explain API gateways in one sentence."}],
    stream=True,
)

for chunk in stream:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)

print()
