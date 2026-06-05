#!/usr/bin/env python3
"""Image generator via Google Vertex AI — supports both Imagen and Nano Banana (Gemini Image).

Set your GCP project via the VERTEX_PROJECT env var (default below is a placeholder).
Auth: gcloud OAuth token (auto-refreshing) — run `gcloud auth login` once.

Two engines:
  --engine imagen  (default) → imagen-4.0-generate-001  — photoreal text→image
  --engine gemini             → gemini-2.5-flash-image  — Nano Banana, multimodal

Usage:
    VERTEX_PROJECT=your-gcp-project python3 generate-vertex.py -p "..." -o ./img.png -a 16:9
    python3 generate-vertex.py -p "..." --engine gemini -m gemini-2.5-flash-image
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import tempfile
import time

DEFAULT_PROJECT = os.environ.get("VERTEX_PROJECT", "your-gcp-project")
DEFAULT_REGION = os.environ.get("VERTEX_REGION", "us-central1")

ENGINE_DEFAULTS = {
    "imagen": "imagen-4.0-generate-001",
    "gemini": "gemini-2.5-flash-image",
}


def get_access_token() -> str | None:
    try:
        proc = subprocess.run(
            ["gcloud", "auth", "print-access-token"],
            capture_output=True, text=True, timeout=15,
        )
    except FileNotFoundError:
        return None
    if proc.returncode != 0 or not proc.stdout.strip():
        return None
    return proc.stdout.strip()


def build_request(engine: str, prompt: str, aspect: str) -> tuple[str, dict]:
    if engine == "imagen":
        return ":predict", {
            "instances": [{"prompt": prompt}],
            "parameters": {"sampleCount": 1, "aspectRatio": aspect},
        }
    if engine == "gemini":
        return ":generateContent", {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {
                "responseModalities": ["IMAGE"],
                "imageConfig": {"aspectRatio": aspect},
            },
        }
    raise ValueError(f"unknown engine: {engine}")


def extract_image_bytes(engine: str, data: dict) -> bytes | None:
    if engine == "imagen":
        preds = data.get("predictions") or []
        if not preds or "bytesBase64Encoded" not in preds[0]:
            return None
        return base64.b64decode(preds[0]["bytesBase64Encoded"])
    if engine == "gemini":
        try:
            parts = data["candidates"][0]["content"]["parts"]
        except (KeyError, IndexError):
            return None
        for p in parts:
            blob = p.get("inlineData") or p.get("inline_data")
            if blob and "data" in blob:
                return base64.b64decode(blob["data"])
        return None
    raise ValueError(f"unknown engine: {engine}")


def generate(prompt: str, output: str, aspect: str, engine: str, model: str,
             project: str, region: str) -> dict:
    token = get_access_token()
    if not token:
        return {"success": False, "error": "gcloud auth failed (run: gcloud auth login)"}

    suffix, body = build_request(engine, prompt, aspect)
    url = (
        f"https://{region}-aiplatform.googleapis.com/v1/projects/{project}"
        f"/locations/{region}/publishers/google/models/{model}{suffix}"
    )

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(body, f, ensure_ascii=False)
        body_path = f.name

    try:
        proc = subprocess.run(
            [
                "curl", "-sS", "--fail-with-body",
                "-X", "POST",
                "-H", f"Authorization: Bearer {token}",
                "-H", "Content-Type: application/json",
                "--data-binary", f"@{body_path}",
                url,
            ],
            capture_output=True, text=True, timeout=300,
        )
    finally:
        os.unlink(body_path)

    if proc.returncode != 0:
        try:
            err = json.loads(proc.stdout)
        except Exception:
            err = {"raw": proc.stdout[:500]}
        return {"success": False, "error": f"curl exit {proc.returncode}", "details": err}

    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {"success": False, "error": "Invalid JSON response", "raw": proc.stdout[:500]}

    img_bytes = extract_image_bytes(engine, data)
    if img_bytes is None:
        return {"success": False, "error": "No image in response", "details": data}

    output_dir = os.path.dirname(os.path.abspath(output))
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output, "wb") as f:
        f.write(img_bytes)

    return {
        "success": True,
        "filePath": os.path.abspath(output),
        "engine": engine,
        "model": model,
        "project": project,
        "bytes": len(img_bytes),
    }


def main():
    parser = argparse.ArgumentParser(description="Generate via Vertex AI (Imagen or Nano Banana)")
    parser.add_argument("--prompt", "-p", required=True)
    parser.add_argument("--output", "-o", default=f"./generated-{int(time.time())}.png")
    parser.add_argument(
        "--aspect-ratio", "-a", default="16:9",
        choices=["1:1", "16:9", "9:16", "4:3", "3:4"],
    )
    parser.add_argument(
        "--engine", "-e", default="imagen",
        choices=["imagen", "gemini"],
        help="imagen = Imagen 4 (photoreal) | gemini = Nano Banana (multimodal)",
    )
    parser.add_argument(
        "--model", "-m", default=None,
        help=(
            "Override model. Defaults — imagen: imagen-4.0-generate-001, "
            "gemini: gemini-2.5-flash-image. Other choices: "
            "imagen-4.0-fast-generate-001, imagen-4.0-ultra-generate-001, "
            "gemini-3-pro-image-preview (Nano Banana Pro)."
        ),
    )
    parser.add_argument("--project", default=DEFAULT_PROJECT)
    parser.add_argument("--region", default=DEFAULT_REGION)
    args = parser.parse_args()

    model = args.model or ENGINE_DEFAULTS[args.engine]

    result = generate(
        args.prompt, args.output, args.aspect_ratio,
        args.engine, model, args.project, args.region,
    )
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result.get("success") else 1)


if __name__ == "__main__":
    main()
