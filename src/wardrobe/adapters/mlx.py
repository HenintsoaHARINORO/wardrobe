"""HTTP client adapter for the local MLX vision/language server."""

import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8080"
DEFAULT_MODEL = "mlx-community/Qwen3-VL-8B-Instruct-4bit"


def parse_json(text):
    clean = text.strip()
    if clean.startswith("```"):
        clean = clean.split("\n", 1)[1] if "\n" in clean else clean
        clean = clean.removesuffix("```").strip()
    start, end = clean.find("{"), clean.rfind("}")
    if start != -1 and end != -1:
        clean = clean[start:end + 1]
    return json.loads(clean)


class MLXClient:
    def __init__(self, base=BASE, model=DEFAULT_MODEL):
        self.base = base
        self.model = model

    def post(self, path, payload):
        req = urllib.request.Request(
            self.base + path,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.loads(r.read())

    def parse_json(self, text):
        return parse_json(text)

    def ask(self, system, user, max_tokens=1800, temperature=0.3, retries=1):
        payload = {
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        }
        for attempt in range(retries + 1):
            res = self.post("/v1/chat/completions", payload)
            text = res["choices"][0]["message"]["content"]
            try:
                return self.parse_json(text)
            except json.JSONDecodeError:
                print(f"(!) Invalid JSON on attempt {attempt + 1}")
        raise ValueError("Model never returned valid JSON")
