"""Fallback models: AimRoute tries the next model in `models` if the first one fails.

`models` is an AimRoute field, so it goes through the SDK's `extra_body`.
Docs: https://aimroute.ai/docs/guides/routing/model-fallbacks
"""
from client import make_client

client = make_client()

response = client.chat.completions.create(
    model="openai/gpt-4o-mini",
    messages=[{"role": "user", "content": "Write a haiku about failover."}],
    max_tokens=40,
    extra_body={"models": ["openai/gpt-4o-mini", "anthropic/claude-haiku-4-5"]},
)

print(response.choices[0].message.content)
print(f"served by: {response.model}")
