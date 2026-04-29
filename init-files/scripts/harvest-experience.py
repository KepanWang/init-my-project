#!/usr/bin/env python3

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_MODEL = "local-model"
DEFAULT_BASE_URL = "http://127.0.0.1:1234/v1"
PROJECT_DOCS = [
    "AGENTS.md",
    "PROJECT.md",
    "DECISIONS.md",
    "SESSION_SUMMARY.md",
    "RUNBOOK.md",
    "TASKS.jsonl",
]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Extract experience candidates from one or more projects via LM Studio."
    )
    parser.add_argument(
        "projects",
        nargs="+",
        help="Project directories to scan.",
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("LM_STUDIO_BASE_URL", DEFAULT_BASE_URL),
        help="LM Studio OpenAI-compatible base URL.",
    )
    parser.add_argument(
        "--model",
        default=os.environ.get("LM_STUDIO_MODEL", DEFAULT_MODEL),
        help="Model name exposed by LM Studio.",
    )
    parser.add_argument(
        "--prompt-file",
        default=str(Path(__file__).resolve().parents[1] / "prompts" / "experience-harvest-system.md"),
        help="System prompt file.",
    )
    parser.add_argument(
        "--output-dir",
        default=str(Path.cwd() / "experience"),
        help="Directory containing the experience candidate files.",
    )
    return parser.parse_args()


def read_text(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def collect_project_context(project_dir):
    project_path = Path(project_dir).resolve()
    docs = {}
    for name in PROJECT_DOCS:
        docs[name] = read_text(project_path / name)
    return {
        "project_name": project_path.name,
        "project_path": str(project_path),
        "documents": docs,
    }


def build_user_prompt(project_contexts):
    return json.dumps(
        {
            "task": "extract_experience_candidates",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "projects": project_contexts,
        },
        ensure_ascii=True,
    )


def call_model(base_url, model, system_prompt, user_prompt):
    payload = {
        "model": model,
        "temperature": 0.1,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError(f"LM Studio request failed: {exc}") from exc

    try:
        content = body["choices"][0]["message"]["content"]
        return json.loads(content)
    except (KeyError, IndexError, json.JSONDecodeError) as exc:
        raise RuntimeError("LM Studio returned an unexpected response") from exc


def append_markdown_entries(path, candidates, header_fields):
    if not candidates:
        return

    with Path(path).open("a", encoding="utf-8") as handle:
        for candidate in candidates:
            candidate.setdefault("date", datetime.now(timezone.utc).date().isoformat())
            for field in header_fields:
                value = first_present(
                    candidate,
                    field.replace(" ", "_").lower(),
                    field.lower(),
                    field,
                )
                handle.write(f"- {field}: {value}\n")
            handle.write("\n")


def first_present(mapping, *keys):
    for key in keys:
        if key in mapping and mapping[key] not in (None, ""):
            return mapping[key]
    return ""


def write_daily_summary(path, result, projects):
    timestamp = datetime.now(timezone.utc).isoformat()
    lines = [
        "# Daily Summary",
        "",
        f"- Run timestamp: {timestamp}",
        f"- Projects scanned: {', '.join(projects)}",
        f"- New common candidates: {len(result.get('common_candidates', []))}",
        f"- New project-specific candidates: {len(result.get('project_specific_candidates', []))}",
        f"- Duplicates removed or merged: {result.get('summary', {}).get('duplicates', 'unknown')}",
        f"- Suggested manual review items: {result.get('summary', {}).get('review_items', 'none')}",
        "",
        "## Model Summary",
        "",
        str(result.get("summary", {})),
        "",
    ]
    Path(path).write_text("\n".join(lines), encoding="utf-8")


def main():
    args = parse_args()
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    system_prompt = read_text(args.prompt_file)
    if not system_prompt:
        raise RuntimeError(f"Prompt file not found or empty: {args.prompt_file}")

    project_contexts = [collect_project_context(project) for project in args.projects]
    user_prompt = build_user_prompt(project_contexts)
    result = call_model(args.base_url, args.model, system_prompt, user_prompt)

    append_markdown_entries(
        output_dir / "common-candidates.md",
        result.get("common_candidates", []),
        ["Date", "Source project", "Candidate type", "Title", "Reason", "Evidence"],
    )
    append_markdown_entries(
        output_dir / "project-specific-candidates.md",
        result.get("project_specific_candidates", []),
        ["Date", "Source project", "Category", "Candidate type", "Title", "Reason", "Evidence"],
    )
    write_daily_summary(output_dir / "daily-summary.md", result, [ctx["project_name"] for ctx in project_contexts])

    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
