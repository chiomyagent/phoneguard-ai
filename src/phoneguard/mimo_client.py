import os
import requests


class MimoClient:
    """Tiny OpenAI-compatible client for MiMo-style chat completions."""

    def __init__(self, api_key: str | None = None, base_url: str | None = None, model: str | None = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY")
        self.base_url = (base_url or os.getenv("MIMO_BASE_URL") or "https://api.xiaomimimo.com/v1").rstrip("/")
        self.model = model or os.getenv("MIMO_MODEL") or "mimo-v2.5"

    def available(self) -> bool:
        return bool(self.api_key)

    def summarize_report(self, report_json: str) -> str:
        if not self.available():
            raise RuntimeError("MIMO_API_KEY is not configured")
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are PhoneGuard AI, a smartphone privacy assistant. Explain app permission risks in simple language."},
                {"role": "user", "content": f"Create a concise user-facing privacy audit summary from this JSON report:\n{report_json}"},
            ],
            "temperature": 0.2,
        }
        response = requests.post(
            f"{self.base_url}/chat/completions",
            headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
            json=payload,
            timeout=45,
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
