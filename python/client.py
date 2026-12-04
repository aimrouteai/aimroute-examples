"""Shared OpenAI SDK client pointed at AimRoute."""
import os

from openai import OpenAI

BASE_URL = "https://api.aimroute.ai/v1"


def make_client() -> OpenAI:
    api_key = os.environ.get("AIMROUTE_API_KEY")
    if not api_key:
        raise SystemExit("Set AIMROUTE_API_KEY first")
    return OpenAI(base_url=BASE_URL, api_key=api_key)
