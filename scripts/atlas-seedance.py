#!/usr/bin/env python3
"""Submit a tag-aware Seedance reference-to-video job through Atlas Cloud."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


CATALOG_URL = "https://api.atlascloud.ai/api/v1/models"
API_BASE = "https://api.atlascloud.ai/api/v1"
DEFAULT_MODEL = "bytedance/seedance-2.0/reference-to-video"
TAG_PATTERN = re.compile(r"(?<![\w@])@[a-z][a-z0-9_]*\b")
TERMINAL_STATUSES = {"completed", "failed", "timeout", "canceled", "cancelled"}


class AtlasError(RuntimeError):
    """Report a user-actionable Atlas integration failure."""


def request_json(
    url: str,
    *,
    method: str = "GET",
    payload: dict[str, Any] | None = None,
    api_key: str | None = None,
    timeout: float = 30,
) -> dict[str, Any]:
    """Make one HTTP request and decode its JSON response."""
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {
        "Accept": "application/json",
        "User-Agent": "ai-film-pipeline-atlas-seedance/1.0",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise AtlasError(f"Atlas returned HTTP {exc.code}: {detail[:500]}") from exc
    except urllib.error.URLError as exc:
        raise AtlasError(f"Atlas request failed: {exc.reason}") from exc

    try:
        decoded = json.loads(body)
    except json.JSONDecodeError as exc:
        raise AtlasError("Atlas returned a non-JSON response") from exc
    if not isinstance(decoded, dict):
        raise AtlasError("Atlas returned an unexpected JSON shape")
    return decoded


def catalog_models(catalog: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract model entries from the current catalog response."""
    models = catalog.get("data")
    if not isinstance(models, list):
        raise AtlasError("Atlas model catalog is missing its data array")
    return [entry for entry in models if isinstance(entry, dict)]


def resolve_model(catalog: dict[str, Any], model_id: str) -> dict[str, Any]:
    """Require an enabled exact model ID and its live schema URL."""
    for entry in catalog_models(catalog):
        if entry.get("model") != model_id:
            continue
        if entry.get("display_console") is not True:
            raise AtlasError(f"Model is not currently enabled: {model_id}")
        if not isinstance(entry.get("schema"), str):
            raise AtlasError(f"Model has no schema URL: {model_id}")
        return entry
    raise AtlasError(f"Model is absent from the current Atlas catalog: {model_id}")


def parse_references(values: list[str]) -> list[tuple[str, str]]:
    """Parse ordered @tag=URL references without accepting duplicates."""
    if not values:
        raise AtlasError("Provide at least one --reference @tag=URL")
    if len(values) > 9:
        raise AtlasError("Seedance reference-to-video accepts at most 9 images")

    references: list[tuple[str, str]] = []
    seen: set[str] = set()
    for value in values:
        tag, separator, url = value.partition("=")
        if separator != "=" or not TAG_PATTERN.fullmatch(tag):
            raise AtlasError(f"Invalid reference '{value}'; use @tag=URL")
        if tag in seen:
            raise AtlasError(f"Duplicate reference tag: {tag}")
        if not url.startswith(("https://", "asset://", "data:")):
            raise AtlasError(
                f"Reference must be an HTTPS URL, asset:// ID, or data URI: {tag}"
            )
        seen.add(tag)
        references.append((tag, url))
    return references


def map_reference_tags(prompt: str, references: list[tuple[str, str]]) -> str:
    """Translate repository-style @tags to Atlas's ordered image references."""
    mapped = prompt
    for index, (tag, _) in enumerate(references, start=1):
        if tag not in mapped:
            raise AtlasError(f"Reference tag does not appear in the prompt: {tag}")
        mapped = mapped.replace(tag, f"image {index}")
    leftovers = sorted(set(TAG_PATTERN.findall(mapped)))
    if leftovers:
        raise AtlasError("Prompt contains unmapped reference tags: " + ", ".join(leftovers))
    return mapped


def input_schema(document: dict[str, Any]) -> dict[str, Any]:
    """Return the authoritative Input schema from an Atlas OpenAPI document."""
    try:
        schema = document["components"]["schemas"]["Input"]
    except (KeyError, TypeError) as exc:
        raise AtlasError("Atlas schema document has no components.schemas.Input") from exc
    if not isinstance(schema, dict):
        raise AtlasError("Atlas Input schema has an unexpected shape")
    return schema


def validate_payload(payload: dict[str, Any], schema: dict[str, Any]) -> None:
    """Validate request keys, required fields, enums, and simple bounds."""
    properties = schema.get("properties")
    if not isinstance(properties, dict):
        raise AtlasError("Atlas Input schema has no properties")
    unknown = sorted(set(payload) - set(properties))
    if unknown:
        raise AtlasError(
            "Payload contains fields absent from the live schema: " + ", ".join(unknown)
        )
    missing = [name for name in schema.get("required", []) if name not in payload]
    if missing:
        raise AtlasError("Payload is missing required fields: " + ", ".join(missing))

    for name, value in payload.items():
        definition = properties.get(name, {})
        allowed = definition.get("enum")
        if isinstance(allowed, list) and value not in allowed:
            raise AtlasError(f"{name} must be one of: {allowed}")
        if isinstance(value, list):
            minimum = definition.get("minItems")
            maximum = definition.get("maxItems")
            if isinstance(minimum, int) and len(value) < minimum:
                raise AtlasError(f"{name} requires at least {minimum} item(s)")
            if isinstance(maximum, int) and len(value) > maximum:
                raise AtlasError(f"{name} accepts at most {maximum} item(s)")


def build_payload(
    args: argparse.Namespace, references: list[tuple[str, str]]
) -> dict[str, Any]:
    """Build the request using only fields exposed by the live schema."""
    prompt = Path(args.prompt_file).read_text(encoding="utf-8").strip()
    if not prompt:
        raise AtlasError("Prompt file is empty")
    return {
        "model": args.model,
        "prompt": map_reference_tags(prompt, references),
        "reference_images": [url for _, url in references],
        "duration": args.duration,
        "resolution": args.resolution,
        "ratio": args.ratio,
        "bitrate_mode": args.bitrate_mode,
        "generate_audio": args.generate_audio,
        "watermark": args.watermark,
        "return_last_frame": args.return_last_frame,
    }


def unwrap_prediction(response: dict[str, Any]) -> dict[str, Any]:
    """Accept direct and data-wrapped prediction responses."""
    data = response.get("data", response)
    if not isinstance(data, dict):
        raise AtlasError("Atlas prediction response has an unexpected shape")
    return data


def poll_prediction(
    request_id: str,
    *,
    api_key: str,
    max_polls: int,
    poll_interval: float,
) -> dict[str, Any]:
    """Poll with a fixed bound; only GET requests are repeated."""
    latest: dict[str, Any] = {"id": request_id, "status": "processing"}
    for attempt in range(max_polls):
        if attempt:
            time.sleep(poll_interval)
        response = request_json(
            f"{API_BASE}/model/prediction/{request_id}", api_key=api_key
        )
        latest = unwrap_prediction(response)
        if str(latest.get("status", "")).lower() in TERMINAL_STATUSES:
            return latest
    raise AtlasError(f"Prediction did not finish after {max_polls} GET polls")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate Seedance video through optional Atlas Cloud access."
    )
    parser.add_argument("--prompt-file", required=True)
    parser.add_argument(
        "--reference",
        action="append",
        default=[],
        metavar="@TAG=URL",
        help="Repeat in the same order references should reach Seedance.",
    )
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--duration", type=int, default=5)
    parser.add_argument("--resolution", default="720p")
    parser.add_argument("--ratio", default="adaptive")
    parser.add_argument("--bitrate-mode", default="standard")
    parser.add_argument(
        "--generate-audio", action=argparse.BooleanOptionalAction, default=True
    )
    parser.add_argument(
        "--watermark", action=argparse.BooleanOptionalAction, default=False
    )
    parser.add_argument(
        "--return-last-frame", action=argparse.BooleanOptionalAction, default=False
    )
    parser.add_argument(
        "--submit",
        action="store_true",
        help=(
            "Make one billable POST. Without this flag, print the validated payload only."
        ),
    )
    parser.add_argument("--max-polls", type=int, default=60)
    parser.add_argument("--poll-interval", type=float, default=5.0)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        references = parse_references(args.reference)
        catalog = request_json(CATALOG_URL)
        model = resolve_model(catalog, args.model)
        schema_document = request_json(model["schema"])
        schema = input_schema(schema_document)
        payload = build_payload(args, references)
        validate_payload(payload, schema)

        if not args.submit:
            print(json.dumps({"mode": "dry-run", "payload": payload}, indent=2))
            return 0

        api_key = os.environ.get("ATLASCLOUD_API_KEY") or os.environ.get(
            "ATLAS_CLOUD_API_KEY"
        )
        if not api_key:
            raise AtlasError("Set ATLASCLOUD_API_KEY before using --submit")

        # Deliberately make exactly one generation POST. Never retry a paid submit.
        created = unwrap_prediction(
            request_json(
                f"{API_BASE}/model/generateVideo",
                method="POST",
                payload=payload,
                api_key=api_key,
                timeout=60,
            )
        )
        request_id = created.get("id")
        if not isinstance(request_id, str) or not request_id:
            raise AtlasError("Atlas accepted the POST without returning a prediction id")
        result = poll_prediction(
            request_id,
            api_key=api_key,
            max_polls=args.max_polls,
            poll_interval=args.poll_interval,
        )
        print(json.dumps(result, indent=2))
        return 0 if str(result.get("status", "")).lower() == "completed" else 1
    except (AtlasError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
