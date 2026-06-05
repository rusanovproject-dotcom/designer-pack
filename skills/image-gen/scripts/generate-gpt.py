#!/usr/bin/env python3
"""Image generator via the OpenAI image model (gpt-image-2), OpenAI-compatible endpoint.

Works with any OpenAI-compatible /v1/images/generations endpoint:
  - OpenAI directly (default base URL https://api.openai.com/v1), or
  - a compatible aggregator/proxy if direct OpenAI billing is unavailable in your
    region — point OPENAI_BASE_URL at it (e.g. https://aihubmix.com/v1).
Configure the base URL via OPENAI_BASE_URL and the key via OPENAI_API_KEY.

Engine routing (see SKILL.md):
  - Default image engine is Nano Banana (generate-vertex.py --engine gemini).
  - Use THIS script only when the author explicitly asks for GPT / OpenAI image
    ("через GPT", "через ChatGPT", "GPT-картинка", "OpenAI image").

Auth: OPENAI_API_KEY env var, or a local skill .env file.

Usage:
    python3 generate-gpt.py -p "..." -o ./img.png -a 16:9
"""
import argparse
import base64
import json
import os
import sys
import time
import urllib.request
import urllib.error

API_BASE = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
DEFAULT_MODEL = os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2")

# aspect-ratio → gpt-image size (supported: 1024x1024 / 1536x1024 / 1024x1536)
ASPECT_TO_SIZE = {
    "1:1": "1024x1024",
    "16:9": "1536x1024",
    "3:2": "1536x1024",
    "4:3": "1536x1024",
    "9:16": "1024x1536",
    "2:3": "1024x1536",
    "3:4": "1024x1536",
}


def load_api_key() -> str | None:
    key = os.environ.get("OPENAI_API_KEY")
    if key:
        return key.strip()
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if os.path.exists(env_path):
        for line in open(env_path):
            line = line.strip()
            if line.startswith("OPENAI_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None


def generate(prompt: str, output: str, aspect: str, model: str) -> dict:
    key = load_api_key()
    if not key:
        return {"success": False, "error": "OPENAI_API_KEY not set (env or skill .env)"}

    size = ASPECT_TO_SIZE.get(aspect, "1024x1024")
    body = json.dumps(
        {"model": model, "prompt": prompt, "size": size, "n": 1},
        ensure_ascii=False,
    ).encode("utf-8")

    req = urllib.request.Request(
        f"{API_BASE}/images/generations",
        data=body,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        return {"success": False, "error": f"HTTP {e.code}", "details": detail}
    except Exception as e:
        return {"success": False, "error": str(e)}

    items = data.get("data") or []
    if not items:
        return {"success": False, "error": "No image in response", "details": str(data)[:400]}

    item = items[0]
    if item.get("b64_json"):
        img_bytes = base64.b64decode(item["b64_json"])
    elif item.get("url"):
        try:
            with urllib.request.urlopen(item["url"], timeout=120) as r:
                img_bytes = r.read()
        except Exception as e:
            return {"success": False, "error": f"fetch url failed: {e}"}
    else:
        return {"success": False, "error": "No b64_json or url in item", "details": str(item)[:300]}

    out_dir = os.path.dirname(os.path.abspath(output))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(output, "wb") as f:
        f.write(img_bytes)

    return {
        "success": True,
        "filePath": os.path.abspath(output),
        "engine": "gpt",
        "model": model,
        "size": size,
        "provider": "openai",
        "bytes": len(img_bytes),
    }


def main():
    parser = argparse.ArgumentParser(description="Generate image via GPT (gpt-image-2), OpenAI-compatible endpoint")
    parser.add_argument("--prompt", "-p", required=True)
    parser.add_argument("--output", "-o", default=f"./generated-gpt-{int(time.time())}.png")
    parser.add_argument(
        "--aspect-ratio", "-a", default="1:1",
        choices=list(ASPECT_TO_SIZE.keys()),
    )
    parser.add_argument("--model", "-m", default=DEFAULT_MODEL, help="default: gpt-image-2")
    args = parser.parse_args()

    result = generate(args.prompt, args.output, args.aspect_ratio, args.model)
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result.get("success") else 1)


if __name__ == "__main__":
    main()
