"""Create an embedding."""
from client import make_client

client = make_client()

response = client.embeddings.create(
    model="openai/text-embedding-3-small",
    input="AimRoute is an OpenAI-compatible API gateway.",
)

vector = response.data[0].embedding
print(f"dimensions: {len(vector)}  first values: {vector[:3]}")
