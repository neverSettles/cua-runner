import os
import sys
import json
import httpx


def log(title: str, payload):
    print(f"\n=== {title} ===")
    if isinstance(payload, (dict, list)):
        print(json.dumps(payload, indent=2)[:2000])
    else:
        print(str(payload)[:2000])


def test_groq() -> None:
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile")
    if not api_key:
        print("[groq] GROQ_API_KEY not set – skipping")
        return
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": "Say hello from Groq."},
        ],
        "temperature": 0.0,
    }
    try:
        r = httpx.post(url, headers=headers, json=body, timeout=30)
        log("groq status", r.status_code)
        data = r.json()
        if r.is_success:
            text = data.get("choices", [{}])[0].get("message", {}).get("content")
            log("groq ok", {"model": model, "text": text})
        else:
            log("groq error", data)
    except Exception as e:
        log("groq exception", str(e))


def test_cerebras() -> None:
    api_key = os.getenv("CEREBRAS_API_KEY")
    model = os.getenv("CEREBRAS_MODEL", "llama3.1-8b")
    if not api_key:
        print("[cerebras] CEREBRAS_API_KEY not set – skipping")
        return
    url = "https://api.cerebras.ai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": "Say hello from Cerebras."},
        ],
        "temperature": 0.0,
    }
    try:
        r = httpx.post(url, headers=headers, json=body, timeout=30)
        log("cerebras status", r.status_code)
        data = r.json()
        if r.is_success:
            text = data.get("choices", [{}])[0].get("message", {}).get("content")
            log("cerebras ok", {"model": model, "text": text})
        else:
            log("cerebras error", data)
    except Exception as e:
        log("cerebras exception", str(e))


def test_gemini() -> None:
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash-preview-04-17")
    if not api_key:
        print("[gemini] GOOGLE_API_KEY/GEMINI_API_KEY not set – skipping")
        return
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    headers = {"Content-Type": "application/json"}
    body = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": "Say hello from Gemini."}],
            }
        ]
    }
    try:
        r = httpx.post(url, headers=headers, json=body, timeout=30)
        log("gemini status", r.status_code)
        data = r.json()
        if r.is_success:
            # Response shape: candidates[0].content.parts[0].text
            candidates = data.get("candidates", [])
            text = None
            if candidates:
                parts = candidates[0].get("content", {}).get("parts", [])
                if parts:
                    text = parts[0].get("text")
            log("gemini ok", {"model": model, "text": text})
        else:
            log("gemini error", data)
    except Exception as e:
        log("gemini exception", str(e))


def main() -> int:
    print("Testing providers (Groq, Cerebras, Gemini) using direct HTTP APIs...")
    test_groq()
    test_cerebras()
    test_gemini()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


