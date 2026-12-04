# AimRoute examples

Small, runnable examples for [AimRoute](https://aimroute.ai): one API and one key, in the OpenAI and Anthropic formats, for
GPT, Claude, Gemini, Grok and Mistral models.

- Base URL: `https://api.aimroute.ai/v1`
- Model ids look like `openai/gpt-4o-mini` or `anthropic/claude-haiku-4-5`; the full list is on
  [aimroute.ai/models](https://aimroute.ai/models) and at `GET /v1/models`.
- Docs: [aimroute.ai/docs](https://aimroute.ai/docs) · Quickstart: [aimroute.ai/docs/quickstart](https://aimroute.ai/docs/quickstart)

## Setup

Create an API key in the AimRoute console and export it:

```bash
export AIMROUTE_API_KEY="your-key"
```

## Examples

| Example | What it shows |
|---|---|
| [`curl/chat.sh`](curl/chat.sh) | A chat completion with plain cURL |
| [`curl/models.sh`](curl/models.sh) | Listing models and prices (no key needed) |
| [`python/chat.py`](python/chat.py) | Chat completion with the OpenAI Python SDK |
| [`python/stream.py`](python/stream.py) | Streaming a reply |
| [`python/fallback.py`](python/fallback.py) | Fallback models: try the next model if the first one fails |
| [`python/embeddings.py`](python/embeddings.py) | Embeddings |
| [`typescript/chat.ts`](typescript/chat.ts) | Chat completion with the OpenAI Node SDK |
| [`typescript/stream.ts`](typescript/stream.ts) | Streaming a reply |

### Python

```bash
cd python
pip install -r requirements.txt
python chat.py
```

### TypeScript

```bash
cd typescript
npm install
npx tsx chat.ts
```

Every example was run against the live API before it was committed.

## License

MIT
