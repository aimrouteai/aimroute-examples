"""Chat completion with the OpenAI Python SDK through AimRoute."""
from client import make_client

client = make_client()

response = client.chat.completions.create(
    model="openai/gpt-4o-mini",
    messages=[{"role": "user", "content": "Say hello in one short sentence."}],
    max_tokens=30,
)

print(response.choices[0].message.content)
print(f"model: {response.model}  tokens: {response.usage.total_tokens}")
