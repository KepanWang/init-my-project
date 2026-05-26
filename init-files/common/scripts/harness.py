#!/usr/bin/env python3

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parent.parent
STATE_PATH = REPO_ROOT / ".harness/state.json"
PROJECT_PATH = REPO_ROOT / "PROJECT.md"
RUNBOOK_PATH = REPO_ROOT / "RUNBOOK.md"
SESSION_SUMMARY_PATH = REPO_ROOT / "SESSION_SUMMARY.md"
DECISIONS_PATH = REPO_ROOT / "DECISIONS.md"
LESSONS_PATH = REPO_ROOT / "memory-bank/lessons-learned.md"
DISCOVERY_PATH = REPO_ROOT / ".harness/intake/discovery.md"
PENDING_REVIEW_PATH = REPO_ROOT / ".harness/pending-review.md"

LEGACY_MEMORY_FILES = [
    "memory-bank/projectbrief.md",
    "memory-bank/product-context.md",
    "memory-bank/active-context.md",
    "memory-bank/tech-context.md",
    "memory-bank/decision-log.md",
]

PLACEHOLDER_PATTERNS = [
    "ACTION REQUIRED",
    "NEEDS CLARIFICATION",
    "YYYY-MM-DD",
    "[FEATURE",
    "[DATE]",
    "[Title]",
]

PROJECT_BLOCKS = {
    "project-status",
    "discovery-summary",
    "tech-context",
    "feature-status",
    "open-questions",
}
RUNBOOK_BLOCKS = {"runbook-status", "commands", "local-dev", "failure-modes"}
SESSION_BLOCKS = {"summary-status", "verification", "next-step", "promotions"}
DECISION_BLOCKS = {"decision-status"}
LESSON_BLOCKS = {"lessons-status"}
DISCOVERY_BLOCKS = {"discovery-intake"}
PENDING_REVIEW_BLOCKS = {"pending-review"}

WORKFLOW_LIMIT = 60
AGENTS_LIMIT = 40
GOVERNANCE_TARGET_TOKENS = 1500
GOVERNANCE_HARD_TOKENS = 2500
MAX_GOVERNANCE_ARTIFACTS = 5
WRAPPER_TOKEN_LIMIT = 200

DISCOVERY_FIELDS = [
    "Name",
    "Purpose",
    "Primary users",
    "Outcome",
    "In scope",
    "Out of scope",
]

TECH_FIELDS = [
    "Runtime/language",
    "Frameworks",
    "Package manager",
    "Install command",
    "Run command",
    "Test command",
    "Lint command",
    "Format command",
    "Build command",
    "Validate command",
    "External services",
    "Deployment target",
    "Security/guardrails",
]

PLAN_FIELD_MAP = {
    "Language/Version": "Runtime/language",
    "Primary Dependencies": "Frameworks",
    "Testing": "Test command",
    "Target Platform": "Deployment target",
    "Constraints": "Security/guardrails",
}


class HarnessError(Exception):
    pass


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def sha256_text(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def relpath(path: Path) -> str:
    return Path(os.path.relpath(path.resolve(), REPO_ROOT.resolve())).as_posix()


def default_state() -> dict[str, Any]:
    return {
        "project_stage": "bootstrap",
        "current_feature": None,
        "accepted_discovery": False,
        "phase_gates": {
            "discovery": False,
            "spec": False,
            "plan": False,
            "tasks": False,
            "implement": False,
            "closeout": False,
        },
        "last_sync": {
            "discovery": None,
            "spec": None,
            "plan": None,
            "tasks": None,
            "closeout": None,
        },
        "pending_conflicts": [],
        "pending_promotions": [],
        "active_queue": [],
        "validate_command": "./scripts/validate.sh",
        "needs_lessons_lookup": False,
        "context_budget": {
            "agents_max_lines": AGENTS_LIMIT,
            "workflow_max_lines": WORKFLOW_LIMIT,
            "wrapper_max_tokens": WRAPPER_TOKEN_LIMIT,
            "governance_target_tokens": GOVERNANCE_TARGET_TOKENS,
            "governance_hard_tokens": GOVERNANCE_HARD_TOKENS,
            "max_governance_artifacts": MAX_GOVERNANCE_ARTIFACTS,
        },
        "managed_block_hashes": {},
    }


def load_state() -> dict[str, Any]:
    state = default_state()
    if STATE_PATH.exists():
        loaded = json.loads(read_text(STATE_PATH))
        state.update(loaded)
        state["phase_gates"] = {**default_state()["phase_gates"], **loaded.get("phase_gates", {})}
        state["last_sync"] = {**default_state()["last_sync"], **loaded.get("last_sync", {})}
        state["context_budget"] = {**default_state()["context_budget"], **loaded.get("context_budget", {})}
    return state


def save_state(state: dict[str, Any]) -> None:
    write_text(STATE_PATH, json.dumps(state, indent=2, sort_keys=True))


def normalize_label(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", label.lower()).strip()


def parse_key_value_block(content: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in content.splitlines():
        match = re.match(r"-\s+([^:]+):\s*(.*)$", line.strip())
        if match:
            values[normalize_label(match.group(1))] = match.group(2).strip()
    return values


def block_pattern(name: str) -> re.Pattern[str]:
    begin = f"<!-- HARNESS:BEGIN {name} -->"
    end = f"<!-- HARNESS:END {name} -->"
    return re.compile(rf"{re.escape(begin)}\n(.*?)\n{re.escape(end)}", re.DOTALL)


def get_block_body(path: Path, name: str) -> str:
    match = block_pattern(name).search(read_text(path))
    if not match:
        raise HarnessError(f"missing managed block {name} in {path}")
    return match.group(1)


def set_block(path: Path, name: str, body: str, state: dict[str, Any]) -> None:
    body = body.strip()
    begin = f"<!-- HARNESS:BEGIN {name} -->"
    end = f"<!-- HARNESS:END {name} -->"
    replacement = f"{begin}\n{body}\n{end}"
    content = read_text(path)
    pattern = block_pattern(name)
    if not pattern.search(content):
        raise HarnessError(f"missing managed block {name} in {path}")
    updated = pattern.sub(replacement, content, count=1)
    write_text(path, updated)
    rel = relpath(path)
    managed = state.setdefault("managed_block_hashes", {})
    managed.setdefault(rel, {})
    managed[rel][name] = sha256_text(body + "\n")


def ensure_file(path: Path, expected_blocks: set[str]) -> None:
    if not path.exists():
        raise HarnessError(f"missing required harness file: {relpath(path)}")
    content = read_text(path)
    for name in expected_blocks:
        begin = f"<!-- HARNESS:BEGIN {name} -->"
        end = f"<!-- HARNESS:END {name} -->"
        if begin not in content or end not in content:
            raise HarnessError(f"missing managed block {name} in {relpath(path)}")


def ensure_core_files() -> None:
    ensure_file(PROJECT_PATH, PROJECT_BLOCKS)
    ensure_file(RUNBOOK_PATH, RUNBOOK_BLOCKS)
    ensure_file(SESSION_SUMMARY_PATH, SESSION_BLOCKS)
    ensure_file(DECISIONS_PATH, DECISION_BLOCKS)
    ensure_file(LESSONS_PATH, LESSON_BLOCKS)
    ensure_file(DISCOVERY_PATH, DISCOVERY_BLOCKS)
    ensure_file(PENDING_REVIEW_PATH, PENDING_REVIEW_BLOCKS)


def most_recent_sync(state: dict[str, Any]) -> str | None:
    values = [value for value in state.get("last_sync", {}).values() if value]
    return sorted(values)[-1] if values else None


def update_project_status(state: dict[str, Any]) -> None:
    feature = state.get("current_feature") or {}
    body = "\n".join(
        [
            f"- Project stage: {state.get('project_stage', 'bootstrap')}",
            f"- Current feature: {feature.get('id', 'none')}",
            f"- Accepted discovery: {'yes' if state.get('accepted_discovery') else 'no'}",
            f"- Last sync: {most_recent_sync(state) or 'never'}",
        ]
    )
    set_block(PROJECT_PATH, "project-status", body, state)


def parse_feature_paths() -> dict[str, str]:
    check_script = REPO_ROOT / ".specify/scripts/bash/check-prerequisites.sh"
    if check_script.exists():
        result = subprocess.run(
            ["bash", str(check_script), "--json", "--paths-only"],
            cwd=REPO_ROOT,
            check=True,
            text=True,
            capture_output=True,
        )
        return json.loads(result.stdout)

    specs = sorted((REPO_ROOT / "specs").glob("*/spec.md"))
    if not specs:
        raise HarnessError("could not resolve current feature paths")
    spec_path = specs[-1]
    feature_dir = spec_path.parent
    return {
        "FEATURE_DIR": str(feature_dir),
        "FEATURE_SPEC": str(spec_path),
        "IMPL_PLAN": str(feature_dir / "plan.md"),
        "TASKS": str(feature_dir / "tasks.md"),
    }


def extract_heading_block(text: str, heading: str) -> str:
    pattern = re.compile(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", re.DOTALL | re.MULTILINE)
    match = pattern.search(text)
    return match.group(1).strip() if match else ""


def required_discovery_fields(values: dict[str, str]) -> list[str]:
    missing = []
    for field in DISCOVERY_FIELDS:
        if not values.get(normalize_label(field)):
            missing.append(field)
    return missing


def contains_placeholders(text: str) -> bool:
    return any(pattern in text for pattern in PLACEHOLDER_PATTERNS)


def sync_discovery(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    values = parse_key_value_block(get_block_body(DISCOVERY_PATH, "discovery-intake"))
    missing = required_discovery_fields(values)
    if missing:
        raise HarnessError("discovery is missing required fields: " + ", ".join(missing))

    discovery_body = "\n".join(
        [
            f"- Name: {values.get('name', '')}",
            f"- Purpose: {values.get('purpose', '')}",
            f"- Primary users: {values.get('primary users', '')}",
            f"- Outcome: {values.get('outcome', '')}",
            f"- In scope: {values.get('in scope', '')}",
            f"- Out of scope: {values.get('out of scope', '')}",
        ]
    )
    tech_body = "\n".join(
        [f"- {field}: {values.get(normalize_label(field), '')}" for field in TECH_FIELDS]
    )
    open_questions = values.get("open questions", "") or "None recorded."
    set_block(PROJECT_PATH, "discovery-summary", discovery_body, state)
    set_block(PROJECT_PATH, "tech-context", tech_body, state)
    set_block(PROJECT_PATH, "open-questions", f"- {open_questions}", state)
    set_block(
        RUNBOOK_PATH,
        "commands",
        "\n".join(
            [
                f"- Install: {values.get('install command', '')}",
                f"- Run locally: {values.get('run command', '')}",
                f"- Test: {values.get('test command', '')}",
                f"- Lint: {values.get('lint command', '')}",
                f"- Format: {values.get('format command', '')}",
                f"- Build: {values.get('build command', '')}",
                f"- Validate all: {values.get('validate command', './scripts/validate.sh')}",
            ]
        ),
        state,
    )
    state["accepted_discovery"] = True
    state["phase_gates"]["discovery"] = True
    state["project_stage"] = "discovery"
    state["validate_command"] = values.get("validate command") or "./scripts/validate.sh"
    state["last_sync"]["discovery"] = utc_now()
    update_project_status(state)
    save_state(state)
    print("discovery synchronized")


def parse_spec_file(path: Path) -> dict[str, Any]:
    text = read_text(path)
    title_match = re.search(r"^# Feature Specification:\s*(.+)$", text, re.MULTILINE)
    branch_match = re.search(r"\*\*Feature Branch\*\*:\s*`([^`]+)`", text)
    status_match = re.search(r"\*\*Status\*\*:\s*([^\n]+)", text)
    stories = [
        {"title": match.group(1).strip(), "priority": match.group(2).strip()}
        for match in re.finditer(r"^### User Story \d+ - (.+?) \(Priority:\s*(P\d+)\)", text, re.MULTILINE)
    ]
    clarifications = sorted(set(re.findall(r"NEEDS CLARIFICATION:[^\]]+", text)))
    return {
        "title": title_match.group(1).strip() if title_match else path.parent.name,
        "branch": branch_match.group(1).strip() if branch_match else path.parent.name,
        "status": status_match.group(1).strip() if status_match else "unknown",
        "stories": stories,
        "clarifications": clarifications,
        "text": text,
    }


def sync_spec(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    paths = parse_feature_paths()
    spec_path = Path(paths["FEATURE_SPEC"])
    parsed = parse_spec_file(spec_path)
    feature_id = spec_path.parent.name
    feature_summary = " | ".join(
        [f"{story['priority']} {story['title']}" for story in parsed["stories"]]
    ) or parsed["title"]
    open_questions = "; ".join(parsed["clarifications"]) if parsed["clarifications"] else "None recorded."
    set_block(
        PROJECT_PATH,
        "feature-status",
        "\n".join(
            [
                f"- Feature id: {feature_id}",
                f"- Spec path: {relpath(spec_path)}",
                f"- Plan path: {relpath(Path(paths['IMPL_PLAN']))}",
                f"- Tasks path: {relpath(Path(paths['TASKS']))}",
                f"- Feature summary: {feature_summary}",
                f"- Open questions: {open_questions}",
            ]
        ),
        state,
    )
    set_block(
        PROJECT_PATH,
        "open-questions",
        "\n".join([f"- {question}" for question in parsed["clarifications"]]) if parsed["clarifications"] else "- None recorded.",
        state,
    )
    state["current_feature"] = {
        "id": feature_id,
        "spec_path": relpath(spec_path),
        "plan_path": relpath(Path(paths["IMPL_PLAN"])),
        "tasks_path": relpath(Path(paths["TASKS"])),
        "title": parsed["title"],
    }
    state["phase_gates"]["spec"] = True
    state["phase_gates"]["plan"] = not parsed["clarifications"] and not contains_placeholders(parsed["text"])
    state["project_stage"] = "spec"
    state["last_sync"]["spec"] = utc_now()
    update_project_status(state)
    save_state(state)
    print("spec synchronized")


def ensure_spec(args: argparse.Namespace) -> None:
    del args
    state = load_state()
    if not state.get("accepted_discovery"):
        raise HarnessError("accepted discovery is missing; run ensure-discovery first")
    spec_path = Path(parse_feature_paths()["FEATURE_SPEC"])
    parsed = parse_spec_file(spec_path)
    blockers: list[str] = []
    if contains_placeholders(parsed["text"]):
        blockers.append("spec.md still contains template placeholders")
    if parsed["clarifications"]:
        blockers.append("spec.md still contains unresolved NEEDS CLARIFICATION markers")
    if not state.get("current_feature"):
        blockers.append("harness state has no current_feature; run sync-spec first")
    if blockers:
        raise HarnessError("; ".join(blockers))
    print("spec gate passed")


def parse_plan_file(path: Path) -> dict[str, str]:
    text = read_text(path)
    fields = {
        key.strip(): value.strip()
        for key, value in re.findall(r"^\*\*([^*]+)\*\*:\s*(.+)$", text, re.MULTILINE)
    }
    summary = extract_heading_block(text, "Summary").splitlines()
    summary_text = next((line.strip() for line in summary if line.strip()), "")
    return {"text": text, "summary": summary_text, **fields}


def sync_plan(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    paths = parse_feature_paths()
    plan_path = Path(paths["IMPL_PLAN"])
    parsed = parse_plan_file(plan_path)
    tech_values = parse_key_value_block(get_block_body(PROJECT_PATH, "tech-context"))
    for plan_key, project_key in PLAN_FIELD_MAP.items():
        value = parsed.get(plan_key, "")
        if value:
            tech_values[normalize_label(project_key)] = value
    tech_values["validate command"] = state.get("validate_command", "./scripts/validate.sh")
    set_block(
        PROJECT_PATH,
        "tech-context",
        "\n".join([f"- {field}: {tech_values.get(normalize_label(field), '')}" for field in TECH_FIELDS]),
        state,
    )
    feature = state.get("current_feature") or {}
    feature_summary = parsed.get("summary", "")
    open_questions = "None recorded."
    if "NEEDS CLARIFICATION" in parsed["text"]:
        open_questions = "Plan still contains unresolved NEEDS CLARIFICATION markers."
    set_block(
        PROJECT_PATH,
        "feature-status",
        "\n".join(
            [
                f"- Feature id: {feature.get('id', Path(paths['FEATURE_DIR']).name)}",
                f"- Spec path: {feature.get('spec_path', relpath(Path(paths['FEATURE_SPEC'])))}",
                f"- Plan path: {relpath(plan_path)}",
                f"- Tasks path: {feature.get('tasks_path', relpath(Path(paths['TASKS'])))}",
                f"- Feature summary: {feature_summary}",
                f"- Open questions: {open_questions}",
            ]
        ),
        state,
    )
    state["phase_gates"]["plan"] = True
    state["phase_gates"]["tasks"] = "NEEDS CLARIFICATION" not in parsed["text"]
    state["project_stage"] = "plan"
    state["last_sync"]["plan"] = utc_now()
    update_project_status(state)
    save_state(state)
    print("plan synchronized")


def ensure_plan(args: argparse.Namespace) -> None:
    del args
    state = load_state()
    if not state.get("current_feature"):
        raise HarnessError("current feature is missing; run sync-spec first")
    plan_path = Path(parse_feature_paths()["IMPL_PLAN"])
    parsed = parse_plan_file(plan_path)
    blockers: list[str] = []
    for key in ["Language/Version", "Primary Dependencies", "Testing", "Target Platform", "Project Type"]:
        value = parsed.get(key, "")
        if not value or "NEEDS CLARIFICATION" in value:
            blockers.append(f"plan.md is missing {key}")
    if "NEEDS CLARIFICATION" in parsed["text"]:
        blockers.append("plan.md still contains unresolved NEEDS CLARIFICATION markers")
    if blockers:
        raise HarnessError("; ".join(blockers))
    print("plan gate passed")


def parse_tasks_file(path: Path) -> list[dict[str, str]]:
    tasks = []
    for line in read_text(path).splitlines():
        match = re.match(r"^- \[( |x|X)\] ([A-Z]\d+)\s*(.*)$", line.strip())
        if not match:
            continue
        status = "done" if match.group(1).lower() == "x" else "todo"
        remainder = match.group(3).strip()
        story_match = re.match(r"(\[P\]\s*)?(\[[^\]]+\]\s*)?(.*)", remainder)
        description = story_match.group(3).strip() if story_match else remainder
        tasks.append({"ref": match.group(2), "status": status, "title": description or remainder})
    return tasks


def rewrite_tasks_jsonl(state: dict[str, Any], feature_id: str, parsed_tasks: list[dict[str, str]]) -> None:
    today = datetime.now().date().isoformat()
    existing = []
    tasks_path = REPO_ROOT / "TASKS.jsonl"
    if tasks_path.exists():
        for line in read_text(tasks_path).splitlines():
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if record.get("source") == "harness" and record.get("feature") == feature_id:
                continue
            existing.append(record)

    feature_key = re.sub(r"[^A-Za-z0-9]+", "-", feature_id).strip("-").upper() or "FEATURE"
    for task in parsed_tasks:
        existing.append(
            {
                "id": f"H-{feature_key}-{task['ref']}",
                "status": task["status"],
                "title": task["title"],
                "source": "harness",
                "feature": feature_id,
                "task_ref": task["ref"],
                "priority": "medium",
                "created": today,
                "updated": today,
                "notes": "Synchronized from specs/<feature>/tasks.md by scripts/harness.py.",
            }
        )

    write_text(tasks_path, "\n".join(json.dumps(record, ensure_ascii=False) for record in existing))
    active = [f"{task['ref']} {task['title']}" for task in parsed_tasks if task["status"] != "done"]
    state["active_queue"] = active[:5]


def sync_tasks(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    paths = parse_feature_paths()
    tasks_path = Path(paths["TASKS"])
    parsed = parse_tasks_file(tasks_path)
    if not parsed:
        raise HarnessError("tasks.md did not produce any executable tasks")
    feature_id = state.get("current_feature", {}).get("id", tasks_path.parent.name)
    rewrite_tasks_jsonl(state, feature_id, parsed)
    state["phase_gates"]["tasks"] = True
    state["phase_gates"]["implement"] = bool(state["active_queue"]) and bool(state.get("validate_command"))
    state["project_stage"] = "tasks"
    state["last_sync"]["tasks"] = utc_now()
    update_project_status(state)
    save_state(state)
    print("tasks synchronized")


def ensure_tasks(args: argparse.Namespace) -> None:
    del args
    state = load_state()
    blockers: list[str] = []
    if not state.get("current_feature"):
        blockers.append("current feature is missing; run sync-spec first")
    if not state.get("active_queue"):
        blockers.append("active queue is empty; run sync-tasks first")
    if not state.get("validate_command"):
        blockers.append("validate command is missing")
    if blockers:
        raise HarnessError("; ".join(blockers))
    print("tasks gate passed")


def task_progress(paths: dict[str, str]) -> tuple[int, int]:
    parsed = parse_tasks_file(Path(paths["TASKS"]))
    done = sum(1 for task in parsed if task["status"] == "done")
    return done, len(parsed)


def ensure_progress_file(path: Path, feature_id: str, done: int, total: int, next_step: str) -> None:
    if path.exists():
        return
    write_text(
        path,
        "\n".join(
            [
                "# Progress",
                "",
                f"- Feature: {feature_id}",
                f"- Completion: {done}/{total}",
                f"- Last closeout: {utc_now()}",
                f"- Next step: {next_step or 'None recorded.'}",
            ]
        ),
    )


def ensure_handoff_file(path: Path, feature_id: str, next_step: str, validate_command: str) -> None:
    if path.exists():
        return
    write_text(
        path,
        "\n".join(
            [
                "# Handoff",
                "",
                f"- Feature: {feature_id}",
                "- Status: handoff-ready",
                f"- Next step: {next_step or 'None recorded.'}",
                f"- Validate: {validate_command}",
                "- Read first: spec.md, plan.md, tasks.md, progress.md",
            ]
        ),
    )


def count_promoted_entries(path: Path) -> int:
    return len(re.findall(r"^### ", read_text(path), re.MULTILINE))


def closeout(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    paths = parse_feature_paths()
    feature_id = state.get("current_feature", {}).get("id", Path(paths["FEATURE_DIR"]).name)
    done, total = task_progress(paths)
    remaining = max(total - done, 0)
    next_step = state.get("active_queue", ["None recorded."])[0] if remaining else "Feature closeout complete."
    progress_path = Path(paths["FEATURE_DIR"]) / "progress.md"
    handoff_path = Path(paths["FEATURE_DIR"]) / "handoff.md"
    ensure_progress_file(progress_path, feature_id, done, total, next_step)
    ensure_handoff_file(handoff_path, feature_id, next_step, state.get("validate_command", "./scripts/validate.sh"))

    set_block(
        SESSION_SUMMARY_PATH,
        "summary-status",
        "\n".join(
            [
                f"- Last update: {utc_now()}",
                f"- Project stage: {'closeout' if remaining == 0 else 'implement'}",
                f"- Current feature: {feature_id}",
                f"- Closeout status: {'ready' if remaining == 0 else 'in progress'}",
            ]
        ),
        state,
    )
    set_block(SESSION_SUMMARY_PATH, "next-step", f"- {next_step}", state)

    decision_status = "durable entries present" if count_promoted_entries(DECISIONS_PATH) > 1 else "no durable promotion"
    lessons_status = "durable entries present" if count_promoted_entries(LESSONS_PATH) > 1 else "no durable promotion"
    set_block(
        DECISIONS_PATH,
        "decision-status",
        "\n".join(
            [
                f"- Last promotion: {decision_status}",
                "- Pending review file: .harness/pending-review.md",
            ]
        ),
        state,
    )
    set_block(
        RUNBOOK_PATH,
        "runbook-status",
        "\n".join(
            [
                "- Last promotion: review RUNBOOK.md free notes for durable procedures",
                f"- Last sync: {utc_now()}",
                "- Pending review file: .harness/pending-review.md",
            ]
        ),
        state,
    )
    set_block(
        LESSONS_PATH,
        "lessons-status",
        "\n".join(
            [
                f"- Last promotion: {lessons_status}",
                f"- Default injection: {'on' if state.get('needs_lessons_lookup') else 'off'}",
            ]
        ),
        state,
    )
    set_block(
        SESSION_SUMMARY_PATH,
        "promotions",
        "\n".join(
            [
                f"- Decisions: {decision_status}",
                "- Runbook: review RUNBOOK.md for durable procedures",
                f"- Lessons: {lessons_status}",
            ]
        ),
        state,
    )

    state["phase_gates"]["closeout"] = True
    state["project_stage"] = "closeout" if remaining == 0 else "implement"
    state["last_sync"]["closeout"] = utc_now()
    update_project_status(state)
    save_state(state)
    print("closeout synchronized")


def estimate_tokens(text: str) -> int:
    return max(1, len(text.split()))


def validate_block_hashes(state: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for rel_path, blocks in state.get("managed_block_hashes", {}).items():
        path = REPO_ROOT / rel_path
        if not path.exists():
            errors.append(f"managed file missing: {rel_path}")
            continue
        for name, expected_hash in blocks.items():
            current = sha256_text(get_block_body(path, name).strip() + "\n")
            if current != expected_hash:
                errors.append(f"managed block drift detected: {rel_path}::{name}")
    return errors


def validate_prompt_budgets() -> list[str]:
    errors: list[str] = []
    agents_lines = sum(1 for _ in (REPO_ROOT / "AGENTS.md").open(encoding="utf-8"))
    if agents_lines > AGENTS_LIMIT:
        errors.append(f"AGENTS.md exceeds {AGENTS_LIMIT} lines")

    workflows_dir = REPO_ROOT / "workflows"
    if workflows_dir.exists():
        for path in sorted(workflows_dir.glob("*.md")):
            lines = sum(1 for _ in path.open(encoding="utf-8"))
            if lines > WORKFLOW_LIMIT:
                errors.append(f"workflow exceeds {WORKFLOW_LIMIT} lines: {relpath(path)}")

    opencode_wrappers = []
    opencode_dir = REPO_ROOT / ".opencode/commands"
    if opencode_dir.exists():
        opencode_wrappers = sorted(opencode_dir.glob("*.md"))

    codex_wrappers = []
    codex_dir = REPO_ROOT / ".agents/skills"
    if codex_dir.exists():
        codex_wrappers = [
            path
            for path in sorted(codex_dir.glob("*/SKILL.md"))
            if path.parent.name in {"discovery", "spec-prep", "plan-prep", "autopilot", "review-qa", "session-handoff", "memory-update"}
        ]

    for path in opencode_wrappers + codex_wrappers:
        tokens = estimate_tokens(read_text(path))
        if tokens > WRAPPER_TOKEN_LIMIT:
            errors.append(f"wrapper exceeds {WRAPPER_TOKEN_LIMIT} token budget: {relpath(path)}")

    governance_artifacts = [path for path in [REPO_ROOT / "AGENTS.md", STATE_PATH, PROJECT_PATH, RUNBOOK_PATH, SESSION_SUMMARY_PATH] if path.exists()]
    total_tokens = sum(estimate_tokens(read_text(path)) for path in governance_artifacts)
    if total_tokens > GOVERNANCE_HARD_TOKENS:
        errors.append(f"governance read set exceeds hard budget: {total_tokens} tokens")
    # The target is an advisory design budget. Real projects often accumulate
    # longer summaries; only the hard cap should block local operation.
    if len(governance_artifacts) > MAX_GOVERNANCE_ARTIFACTS:
        errors.append("governance artifact count exceeds configured read cap")
    return errors


def validate_canonical_layout() -> list[str]:
    errors = []
    for rel_path in LEGACY_MEMORY_FILES:
        if (REPO_ROOT / rel_path).exists():
            errors.append(f"legacy memory file still present: {rel_path}")
    return errors


def validate_required_content(state: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if state.get("accepted_discovery"):
        discovery_values = parse_key_value_block(get_block_body(PROJECT_PATH, "discovery-summary"))
        for field in DISCOVERY_FIELDS:
            if not discovery_values.get(normalize_label(field)):
                errors.append(f"PROJECT.md is missing discovery field: {field}")

    if state.get("current_feature"):
        if not state.get("last_sync", {}).get("closeout"):
            errors.append("closeout has not been synchronized")
        feature_status = parse_key_value_block(get_block_body(PROJECT_PATH, "feature-status"))
        if feature_status.get("feature id") != state["current_feature"].get("id"):
            errors.append("PROJECT.md current feature does not match .harness/state.json")
    return errors


def validate_governance(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    errors: list[str] = []
    errors.extend(validate_canonical_layout())
    errors.extend(validate_block_hashes(state))
    errors.extend(validate_prompt_budgets())
    errors.extend(validate_required_content(state))

    for path in [PROJECT_PATH, RUNBOOK_PATH, SESSION_SUMMARY_PATH]:
        if contains_placeholders(read_text(path)):
            errors.append(f"placeholder text still present in {relpath(path)}")

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        raise HarnessError("governance validation failed")
    print("governance validation passed")


def init_harness(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    for path in [PROJECT_PATH, RUNBOOK_PATH, SESSION_SUMMARY_PATH, DECISIONS_PATH, LESSONS_PATH]:
        for block_name in re.findall(r"<!-- HARNESS:BEGIN ([^ ]+) -->", read_text(path)):
            body = get_block_body(path, block_name).strip()
            rel = relpath(path)
            state.setdefault("managed_block_hashes", {}).setdefault(rel, {})
            state["managed_block_hashes"][rel][block_name] = sha256_text(body + "\n")
    update_project_status(state)
    save_state(state)
    print("harness initialized")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Harness state and governance helper.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("init").set_defaults(func=init_harness)
    subparsers.add_parser("ensure-discovery").set_defaults(func=sync_discovery)
    subparsers.add_parser("sync-spec").set_defaults(func=sync_spec)
    subparsers.add_parser("ensure-spec").set_defaults(func=ensure_spec)
    subparsers.add_parser("sync-plan").set_defaults(func=sync_plan)
    subparsers.add_parser("ensure-plan").set_defaults(func=ensure_plan)
    subparsers.add_parser("sync-tasks").set_defaults(func=sync_tasks)
    subparsers.add_parser("ensure-tasks").set_defaults(func=ensure_tasks)
    subparsers.add_parser("closeout").set_defaults(func=closeout)
    subparsers.add_parser("validate-governance").set_defaults(func=validate_governance)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(args)
    except HarnessError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as exc:
        print(exc.stderr or str(exc), file=sys.stderr)
        return exc.returncode or 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
