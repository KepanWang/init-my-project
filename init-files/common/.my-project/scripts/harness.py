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
REPO_ROOT = SCRIPT_PATH.parents[2]
PATH_REGISTRY_PATH = REPO_ROOT / ".my-project/path-registry.json"


PLACEHOLDER_PATTERNS = [
    "ACTION REQUIRED",
    "NEEDS CLARIFICATION",
    "YYYY-MM-DD",
    "[FEATURE",
    "[DATE]",
    "[Title]",
]

WORKFLOW_LIMIT = 70
AGENTS_LIMIT = 48
GOVERNANCE_TARGET_TOKENS = 1800
GOVERNANCE_HARD_TOKENS = 3000
MAX_GOVERNANCE_ARTIFACTS = 5
WRAPPER_TOKEN_LIMIT = 240
TASKS_ACTIVE_WINDOW = 10
MANUAL_TASKS_ACTIVE_WINDOW = 20
DURABLE_SOFT_TOKENS = 1200
DURABLE_RECENT_ENTRIES = 20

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


def default_registry() -> dict[str, dict[str, str]]:
    return {
        "project": {
            "project": ".my-project/PROJECT.md",
            "decisions": ".my-project/DECISIONS.md",
            "runbook": ".my-project/RUNBOOK.md",
            "tasks_jsonl": ".my-project/TASKS.jsonl",
            "session_summary": ".my-project/SESSION_SUMMARY.md",
            "lessons": ".my-project/memory/lessons-learned.md",
            "goals_root": ".my-project/goals",
            "active_goal": ".my-project/goals/active.md",
            "goal_history": ".my-project/goals/history.md",
            "raw_root": ".my-project/raw",
            "workflow_root": ".my-project/workflows",
            "workflow_docs_root": ".my-project/docs/workflow",
            "skill_tests_root": ".my-project/skill-tests",
            "tooling_root": ".my-project/docs/tooling",
            "roles_root": ".my-project/docs/roles",
            "scripts_root": ".my-project/scripts",
        },
        "harness": {
            "state": ".harness/state.json",
            "pending_review": ".harness/pending-review.md",
            "intake_discovery": ".harness/intake/discovery.md",
            "intake_review_feedback": ".harness/intake/review-feedback.md",
        },
        "commands": {
            "harness": "python3 .my-project/scripts/harness.py",
            "validate_all": "./.my-project/scripts/validate.sh",
            "validate_governance": "./.my-project/scripts/validate-governance.sh",
        },
    }


def load_registry() -> dict[str, dict[str, str]]:
    registry = default_registry()
    if PATH_REGISTRY_PATH.exists():
        loaded = json.loads(PATH_REGISTRY_PATH.read_text(encoding="utf-8"))
        for section, values in loaded.items():
            registry.setdefault(section, {})
            registry[section].update(values)
    return registry


REGISTRY = load_registry()


def registry_path(section: str, key: str) -> Path:
    return REPO_ROOT / REGISTRY[section][key]


STATE_PATH = registry_path("harness", "state")
PROJECT_PATH = registry_path("project", "project")
RUNBOOK_PATH = registry_path("project", "runbook")
SESSION_SUMMARY_PATH = registry_path("project", "session_summary")
DECISIONS_PATH = registry_path("project", "decisions")
TASKS_JSONL_PATH = registry_path("project", "tasks_jsonl")
LESSONS_PATH = registry_path("project", "lessons")
DISCOVERY_PATH = registry_path("harness", "intake_discovery")
REVIEW_FEEDBACK_PATH = registry_path("harness", "intake_review_feedback")
PENDING_REVIEW_PATH = registry_path("harness", "pending_review")
WORKFLOWS_ROOT = registry_path("project", "workflow_root")
WORKFLOW_DOCS_ROOT = registry_path("project", "workflow_docs_root")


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
REVIEW_FEEDBACK_BLOCKS = {"review-feedback"}
PENDING_REVIEW_BLOCKS = {"pending-review"}
HASH_TRACKED_PATHS = {
    PROJECT_PATH,
    RUNBOOK_PATH,
    SESSION_SUMMARY_PATH,
    DECISIONS_PATH,
    LESSONS_PATH,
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
            "analyze": False,
            "implement": False,
            "reverify": False,
            "closeout": False,
        },
        "last_sync": {
            "discovery": None,
            "spec": None,
            "plan": None,
            "tasks": None,
            "analyze": None,
            "review_feedback": None,
            "closeout": None,
        },
        "pending_conflicts": [],
        "pending_promotions": [],
        "active_queue": [],
        "validate_command": REGISTRY["commands"]["validate_all"],
        "change_mode": "patch",
        "delta_scope": None,
        "affected_artifacts": [],
        "review_feedback_status": "clear",
        "needs_lessons_lookup": False,
        "active_goal": {
            "id": None,
            "summary": None,
            "status": "none",
            "started_at": None,
            "source": REGISTRY["project"]["active_goal"],
        },
        "tasks_sync": {
            "source_feature": None,
            "source_tasks_path": None,
            "source_tasks_hash": None,
            "last_synced_at": None,
            "jsonl_path": REGISTRY["project"]["tasks_jsonl"],
            "stale": False,
        },
        "context_budget": {
            "agents_max_lines": AGENTS_LIMIT,
            "workflow_max_lines": WORKFLOW_LIMIT,
            "wrapper_max_tokens": WRAPPER_TOKEN_LIMIT,
            "governance_target_tokens": GOVERNANCE_TARGET_TOKENS,
            "governance_hard_tokens": GOVERNANCE_HARD_TOKENS,
            "max_governance_artifacts": MAX_GOVERNANCE_ARTIFACTS,
            "tasks_active_window": TASKS_ACTIVE_WINDOW,
            "manual_tasks_active_window": MANUAL_TASKS_ACTIVE_WINDOW,
            "durable_soft_tokens": DURABLE_SOFT_TOKENS,
            "durable_recent_entries": DURABLE_RECENT_ENTRIES,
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
        state["context_budget"] = {
            **default_state()["context_budget"],
            **loaded.get("context_budget", {}),
        }
        state["tasks_sync"] = {**default_state()["tasks_sync"], **loaded.get("tasks_sync", {})}
    return state


def save_state(state: dict[str, Any]) -> None:
    write_text(STATE_PATH, json.dumps(state, indent=2, sort_keys=True, ensure_ascii=False))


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
    if not PATH_REGISTRY_PATH.exists():
        raise HarnessError("missing required harness file: .my-project/path-registry.json")
    ensure_file(PROJECT_PATH, PROJECT_BLOCKS)
    ensure_file(RUNBOOK_PATH, RUNBOOK_BLOCKS)
    ensure_file(SESSION_SUMMARY_PATH, SESSION_BLOCKS)
    ensure_file(DECISIONS_PATH, DECISION_BLOCKS)
    ensure_file(LESSONS_PATH, LESSON_BLOCKS)
    ensure_file(DISCOVERY_PATH, DISCOVERY_BLOCKS)
    ensure_file(REVIEW_FEEDBACK_PATH, REVIEW_FEEDBACK_BLOCKS)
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
            f"- Active goal: {state.get('active_goal', {}).get('summary') or 'none'}",
            f"- Accepted discovery: {'yes' if state.get('accepted_discovery') else 'no'}",
            f"- Last sync: {most_recent_sync(state) or 'never'}",
        ]
    )
    set_block(PROJECT_PATH, "project-status", body, state)


def repo_relative_or_absolute_path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else REPO_ROOT / path


def normalize_path(value: str | Path) -> str:
    path = Path(value)
    if not path.is_absolute():
        path = REPO_ROOT / path
    return str(path.resolve(strict=False))


def spec_kit_feature_paths() -> dict[str, str] | None:
    check_script = REPO_ROOT / ".specify/scripts/bash/check-prerequisites.sh"
    if check_script.exists():
        try:
            result = subprocess.run(
                ["bash", str(check_script), "--json", "--paths-only"],
                cwd=REPO_ROOT,
                check=True,
                text=True,
                capture_output=True,
            )
        except subprocess.CalledProcessError:
            return None
        return json.loads(result.stdout)
    return None


def state_feature_paths(state: dict[str, Any]) -> dict[str, str] | None:
    feature = state.get("current_feature")
    if not feature:
        return None
    spec_path = repo_relative_or_absolute_path(feature.get("spec_path", ""))
    plan_path = repo_relative_or_absolute_path(feature.get("plan_path", ""))
    tasks_path = repo_relative_or_absolute_path(feature.get("tasks_path", ""))
    feature_dir = spec_path.parent
    return {
        "FEATURE_DIR": str(feature_dir),
        "FEATURE_SPEC": str(spec_path),
        "IMPL_PLAN": str(plan_path),
        "TASKS": str(tasks_path),
    }


def assert_feature_paths_exist(paths: dict[str, str], required_keys: list[str] | None = None) -> None:
    required_keys = required_keys or ["FEATURE_SPEC", "IMPL_PLAN", "TASKS"]
    missing = [
        key
        for key in required_keys
        if not Path(paths[key]).exists()
    ]
    if missing:
        names = ", ".join(missing)
        raise HarnessError(f"current feature paths are incomplete or missing: {names}")


def parse_feature_paths(
    state: dict[str, Any] | None = None,
    *,
    prefer_state: bool = True,
    require_existing: bool = True,
    required_keys: list[str] | None = None,
) -> dict[str, str]:
    if prefer_state and state is not None:
        paths = state_feature_paths(state)
        if paths:
            probe = spec_kit_feature_paths()
            if probe:
                mismatches = [
                    key
                    for key in ["FEATURE_DIR", "FEATURE_SPEC", "IMPL_PLAN", "TASKS"]
                    if normalize_path(probe[key]) != normalize_path(paths[key])
                ]
                if mismatches:
                    keys = ", ".join(mismatches)
                    raise HarnessError(
                        "Spec Kit resolved a different feature than .harness/state.json "
                        f"for: {keys}; run sync-spec only after intentionally switching features"
                    )
            if require_existing:
                assert_feature_paths_exist(paths, required_keys)
            return paths

    paths = spec_kit_feature_paths()
    if paths:
        if require_existing:
            assert_feature_paths_exist(paths, required_keys)
        return paths
    raise HarnessError("could not resolve current feature paths from .harness/state.json or Spec Kit")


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
                f"- Validate all: {values.get('validate command', REGISTRY['commands']['validate_all'])}",
            ]
        ),
        state,
    )
    state["accepted_discovery"] = True
    state["phase_gates"]["discovery"] = True
    state["project_stage"] = "discovery"
    state["validate_command"] = values.get("validate command") or REGISTRY["commands"]["validate_all"]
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
    ensure_core_files()
    state = load_state()
    paths = parse_feature_paths(state, prefer_state=False, required_keys=["FEATURE_SPEC"])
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
        "\n".join([f"- {question}" for question in parsed["clarifications"]])
        if parsed["clarifications"]
        else "- None recorded.",
        state,
    )
    state["current_feature"] = {
        "id": feature_id,
        "spec_path": relpath(spec_path),
        "plan_path": relpath(Path(paths["IMPL_PLAN"])),
        "tasks_path": relpath(Path(paths["TASKS"])),
        "title": parsed["title"],
    }
    if getattr(args, "change_mode", None):
        state["change_mode"] = args.change_mode
        state["delta_scope"] = args.delta_scope or None
        state["affected_artifacts"] = args.affected_artifact or []
    elif state.get("change_mode") not in {"patch", "spec-change"}:
        state["change_mode"] = "patch"
        state["delta_scope"] = None
        state["affected_artifacts"] = []
    state["phase_gates"]["spec"] = True
    state["phase_gates"]["plan"] = False
    state["phase_gates"]["tasks"] = False
    state["phase_gates"]["analyze"] = False
    state["phase_gates"]["implement"] = False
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
    blockers: list[str] = []
    if not state.get("current_feature"):
        blockers.append("harness state has no current_feature; run sync-spec first")
    if blockers:
        raise HarnessError("; ".join(blockers))
    spec_path = Path(parse_feature_paths(state, required_keys=["FEATURE_SPEC"])["FEATURE_SPEC"])
    parsed = parse_spec_file(spec_path)
    if contains_placeholders(parsed["text"]):
        blockers.append("spec.md still contains template placeholders")
    if parsed["clarifications"]:
        blockers.append("spec.md still contains unresolved NEEDS CLARIFICATION markers")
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
    if not state.get("phase_gates", {}).get("spec"):
        raise HarnessError("spec gate has not passed; run sync-spec before sync-plan")
    paths = parse_feature_paths(state, required_keys=["FEATURE_SPEC", "IMPL_PLAN"])
    plan_path = Path(paths["IMPL_PLAN"])
    parsed = parse_plan_file(plan_path)
    tech_values = parse_key_value_block(get_block_body(PROJECT_PATH, "tech-context"))
    for plan_key, project_key in PLAN_FIELD_MAP.items():
        value = parsed.get(plan_key, "")
        if value:
            tech_values[normalize_label(project_key)] = value
    tech_values["validate command"] = state.get("validate_command", REGISTRY["commands"]["validate_all"])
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
    state["phase_gates"]["tasks"] = False
    state["phase_gates"]["analyze"] = False
    state["phase_gates"]["implement"] = False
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
    plan_path = Path(parse_feature_paths(state, required_keys=["FEATURE_SPEC", "IMPL_PLAN"])["IMPL_PLAN"])
    parsed = parse_plan_file(plan_path)
    blockers: list[str] = []
    if not state.get("phase_gates", {}).get("plan"):
        blockers.append("plan gate has not passed; run sync-plan after /speckit-plan before task generation")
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


def current_tasks_hash(tasks_path: Path) -> str:
    return sha256_text(read_text(tasks_path))


def rewrite_tasks_jsonl(state: dict[str, Any], feature_id: str, tasks_path: Path, parsed_tasks: list[dict[str, str]]) -> None:
    today = datetime.now().date().isoformat()
    retained_records: list[dict[str, Any]] = []
    prior_runtime: dict[str, dict[str, Any]] = {}
    tasks_window = context_budget_int(state, "tasks_active_window", TASKS_ACTIVE_WINDOW, minimum=1)
    manual_window = context_budget_int(state, "manual_tasks_active_window", MANUAL_TASKS_ACTIVE_WINDOW, minimum=0)

    if TASKS_JSONL_PATH.exists():
        for line in read_text(TASKS_JSONL_PATH).splitlines():
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if record.get("source") == "harness":
                task_ref = record.get("task_ref")
                if task_ref:
                    prior_runtime[task_ref] = record
                continue
            if record.get("status") != "done":
                retained_records.append(record)

    feature_key = re.sub(r"[^A-Za-z0-9]+", "-", feature_id).strip("-").upper() or "FEATURE"
    generated_candidates: list[tuple[int, dict[str, Any]]] = []
    for index, task in enumerate(parsed_tasks):
        if task["status"] == "done":
            continue
        previous = prior_runtime.get(task["ref"], {})
        runtime_status = previous.get("status")
        status = runtime_status if runtime_status in {"in_progress", "blocked"} else "todo"
        generated_candidates.append(
            (
                index,
                {
                    "id": f"H-{feature_key}-{task['ref']}",
                    "status": status,
                    "title": task["title"],
                    "source": "harness",
                    "feature": feature_id,
                    "task_ref": task["ref"],
                    "priority": previous.get("priority", "medium"),
                    "created": previous.get("created", today),
                    "updated": today,
                    "notes": previous.get(
                        "notes",
                        "Active window derived from specs/<feature>/tasks.md by .my-project/scripts/harness.py.",
                    ),
                },
            )
        )

    status_priority = {"blocked": 0, "in_progress": 1, "todo": 2}
    generated_candidates.sort(key=lambda item: (status_priority.get(item[1].get("status"), 3), item[0]))
    generated_records = [record for _, record in generated_candidates[:tasks_window]]

    retained_records.sort(key=lambda record: record.get("updated") or record.get("created") or "", reverse=True)
    retained_records.sort(key=lambda record: status_priority.get(record.get("status"), 3))
    retained_records = retained_records[:manual_window]

    all_records = retained_records + generated_records
    if all_records:
        write_text(TASKS_JSONL_PATH, "\n".join(json.dumps(record, ensure_ascii=False) for record in all_records))
    else:
        TASKS_JSONL_PATH.parent.mkdir(parents=True, exist_ok=True)
        TASKS_JSONL_PATH.write_text("", encoding="utf-8")

    active_by_ref = {record["task_ref"]: record for record in generated_records if record.get("source") == "harness"}
    state["active_queue"] = [
        f"{task['ref']} {task['title']}"
        for task in parsed_tasks
        if task["status"] != "done" and task["ref"] in active_by_ref
    ][:5]
    state["tasks_sync"] = {
        "source_feature": feature_id,
        "source_tasks_path": relpath(tasks_path),
        "source_tasks_hash": current_tasks_hash(tasks_path),
        "last_synced_at": utc_now(),
        "jsonl_path": REGISTRY["project"]["tasks_jsonl"],
        "stale": False,
        "active_window": tasks_window,
        "manual_window": manual_window,
        "total_open_tasks": len([task for task in parsed_tasks if task["status"] != "done"]),
        "emitted_harness_tasks": len(generated_records),
        "retained_manual_tasks": len(retained_records),
    }


def sync_tasks(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    if not state.get("phase_gates", {}).get("plan"):
        raise HarnessError("plan gate has not passed; run sync-plan before sync-tasks")
    paths = parse_feature_paths(state)
    tasks_path = Path(paths["TASKS"])
    parsed = parse_tasks_file(tasks_path)
    if not parsed:
        raise HarnessError("tasks.md did not produce any executable tasks")
    feature_id = state.get("current_feature", {}).get("id", tasks_path.parent.name)
    rewrite_tasks_jsonl(state, feature_id, tasks_path, parsed)
    state["phase_gates"]["tasks"] = True
    state["phase_gates"]["analyze"] = False
    state["phase_gates"]["implement"] = False
    state["project_stage"] = "tasks"
    state["last_sync"]["tasks"] = utc_now()
    update_project_status(state)
    save_state(state)
    print("tasks synchronized")


def ensure_tasks_freshness(state: dict[str, Any], tasks_path: Path) -> None:
    current_hash = current_tasks_hash(tasks_path)
    synced_hash = state.get("tasks_sync", {}).get("source_tasks_hash")
    if synced_hash != current_hash:
        state["tasks_sync"]["stale"] = True
        save_state(state)
        raise HarnessError("tasks.md changed after the last sync; run sync-tasks before continuing")
    state["tasks_sync"]["stale"] = False


def ensure_analyze(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    blockers: list[str] = []
    if not state.get("current_feature"):
        blockers.append("current feature is missing; run sync-spec first")
    if not state.get("phase_gates", {}).get("plan"):
        blockers.append("plan gate has not passed; finish /speckit-plan and sync-plan before analyze")
    if not state.get("phase_gates", {}).get("tasks"):
        blockers.append("tasks gate has not passed; finish /speckit-tasks and sync-tasks before analyze")
    if state.get("current_feature"):
        try:
            tasks_path = Path(parse_feature_paths(state)["TASKS"])
            ensure_tasks_freshness(state, tasks_path)
        except HarnessError as exc:
            blockers.append(str(exc))
    if blockers:
        save_state(state)
        raise HarnessError("; ".join(blockers))
    save_state(state)
    print("analyze gate ready")


def sync_analyze(args: argparse.Namespace) -> None:
    ensure_core_files()
    state = load_state()
    if not state.get("phase_gates", {}).get("plan"):
        raise HarnessError("plan gate has not passed; run sync-plan before sync-analyze")
    if not state.get("phase_gates", {}).get("tasks"):
        raise HarnessError("tasks gate has not passed; run sync-tasks before sync-analyze")
    tasks_path = Path(parse_feature_paths(state)["TASKS"])
    ensure_tasks_freshness(state, tasks_path)
    status = args.status
    summary = (args.summary or "").strip()
    if status == "passed":
        state["phase_gates"]["analyze"] = True
        state["phase_gates"]["implement"] = bool(state.get("active_queue")) and bool(state.get("validate_command"))
        state["project_stage"] = "analyze"
        state["pending_conflicts"] = []
    else:
        state["phase_gates"]["analyze"] = False
        state["phase_gates"]["implement"] = False
        state["project_stage"] = "analyze"
        if summary:
            conflicts = state.get("pending_conflicts", [])
            if summary not in conflicts:
                conflicts.append(summary)
            state["pending_conflicts"] = conflicts
    state["last_sync"]["analyze"] = utc_now()
    update_project_status(state)
    save_state(state)
    print(f"analyze synchronized ({status})")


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
    if not state.get("phase_gates", {}).get("analyze"):
        blockers.append("analyze gate has not passed; run sync-analyze --status passed first")
    if state.get("pending_conflicts"):
        blockers.append("pending analyze conflicts exist; rerun analyze until it passes")
    if state.get("current_feature"):
        try:
            tasks_path = Path(parse_feature_paths(state)["TASKS"])
            ensure_tasks_freshness(state, tasks_path)
        except HarnessError as exc:
            blockers.append(str(exc))
    if blockers:
        save_state(state)
        raise HarnessError("; ".join(blockers))
    save_state(state)
    print("tasks gate passed")


def read_review_feedback_items() -> list[str]:
    body = get_block_body(REVIEW_FEEDBACK_PATH, "review-feedback").strip()
    if not body or body == "- None.":
        return []
    return [line.strip() for line in body.splitlines() if line.strip()]


def sync_review_feedback(args: argparse.Namespace) -> None:
    ensure_core_files()
    state = load_state()
    items = read_review_feedback_items()
    state["review_feedback_status"] = "pending" if items else "clear"
    if getattr(args, "change_mode", None):
        state["change_mode"] = args.change_mode
        state["delta_scope"] = args.delta_scope or None
        state["affected_artifacts"] = args.affected_artifact or []
    elif not items:
        state["change_mode"] = "patch"
        state["delta_scope"] = None
        state["affected_artifacts"] = []
    state["last_sync"]["review_feedback"] = utc_now()
    save_state(state)
    print(f"review feedback synchronized ({state['review_feedback_status']})")


def parse_hook_scalar(value: str) -> Any:
    value = value.strip()
    if value in {"null", "~"}:
        return None
    if value == "true":
        return True
    if value == "false":
        return False
    if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
        return value[1:-1]
    return value


def extension_hook_entries(hook_name: str) -> list[dict[str, Any]]:
    path = REPO_ROOT / ".specify/extensions.yml"
    if not path.exists():
        return []
    entries: list[dict[str, Any]] = []
    in_hooks = False
    in_section = False
    current: dict[str, Any] | None = None
    for raw_line in read_text(path).splitlines():
        if raw_line == "hooks:":
            in_hooks = True
            in_section = False
            continue
        if not in_hooks:
            continue
        section_match = re.match(r"^  ([A-Za-z0-9_]+):\s*$", raw_line)
        if section_match:
            if current:
                entries.append(current)
                current = None
            in_section = section_match.group(1) == hook_name
            continue
        if not in_section:
            continue
        item_match = re.match(r"^  - ([A-Za-z0-9_]+):\s*(.*)$", raw_line)
        if item_match:
            if current:
                entries.append(current)
            current = {item_match.group(1): parse_hook_scalar(item_match.group(2))}
            continue
        field_match = re.match(r"^    ([A-Za-z0-9_]+):\s*(.*)$", raw_line)
        if field_match and current is not None:
            current[field_match.group(1)] = parse_hook_scalar(field_match.group(2))
    if current:
        entries.append(current)
    return entries


HOOK_COMMANDS: dict[str, list[str] | None] = {
    "speckit.harness.init": ["init"],
    "speckit.harness.ensure.discovery": ["ensure-discovery"],
    "speckit.harness.ensure.spec": ["ensure-spec"],
    "speckit.harness.ensure.plan": ["ensure-plan"],
    "speckit.harness.ensure.analyze": ["ensure-analyze"],
    "speckit.harness.ensure.tasks": ["ensure-tasks"],
    "speckit.harness.sync.spec": ["sync-spec"],
    "speckit.harness.sync.plan": ["sync-plan"],
    "speckit.harness.sync.tasks": ["sync-tasks"],
    "speckit.harness.closeout": ["closeout"],
    "speckit.harness.sync.analyze": None,
}


def run_hook(args: argparse.Namespace) -> None:
    entries = extension_hook_entries(args.hook)
    if not entries:
        print(f"no hook entries for {args.hook}")
        return
    for entry in entries:
        if entry.get("enabled") is False:
            continue
        condition = entry.get("condition")
        if condition not in {None, ""}:
            print(f"skipping conditional hook {entry.get('command')}: condition evaluation is external")
            continue
        command = str(entry.get("command", ""))
        if entry.get("extension") != "harness":
            print(f"skipping non-harness hook {command}")
            continue
        mapped = HOOK_COMMANDS.get(command)
        if mapped is None:
            raise HarnessError(
                f"{command} requires contextual arguments; run the matching harness command explicitly"
            )
        result = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), *mapped],
            cwd=REPO_ROOT,
            text=True,
            capture_output=True,
        )
        if result.stdout:
            print(result.stdout, end="")
        if result.returncode != 0:
            if result.stderr:
                print(result.stderr, file=sys.stderr, end="")
            raise HarnessError(f"hook failed: {command}")


def task_progress(paths: dict[str, str]) -> tuple[int, int]:
    parsed = parse_tasks_file(Path(paths["TASKS"]))
    done = sum(1 for task in parsed if task["status"] == "done")
    return done, len(parsed)


def write_progress_file(path: Path, feature_id: str, done: int, total: int, next_step: str) -> None:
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


def count_promoted_entries(path: Path) -> int:
    return len(re.findall(r"^### ", read_text(path), re.MULTILINE))


def pending_review_items() -> list[str]:
    body = get_block_body(PENDING_REVIEW_PATH, "pending-review").strip()
    if not body or body == "- None.":
        return []
    return [line.strip() for line in body.splitlines() if line.strip()]


def closeout_blockers(state: dict[str, Any], *, require_analyze: bool) -> list[str]:
    blockers: list[str] = []
    if read_review_feedback_items():
        blockers.append("review feedback is still pending; clear .harness/intake/review-feedback.md first")
    if pending_review_items():
        blockers.append("pending promotion items still exist; clear .harness/pending-review.md first")
    if state.get("pending_conflicts"):
        blockers.append("pending analyze conflicts exist; rerun analyze until it passes")
    if require_analyze and state.get("active_queue") and not state.get("phase_gates", {}).get("analyze"):
        blockers.append("analyze gate has not passed")
    return blockers


def sync_durable_status_blocks(state: dict[str, Any]) -> None:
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


def session_closeout(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    blockers = closeout_blockers(state, require_analyze=False)
    if blockers:
        save_state(state)
        raise HarnessError("; ".join(blockers))

    feature = state.get("current_feature") or {}
    active_goal = state.get("active_goal") or {}
    next_step = (
        f"Continue active goal: {active_goal.get('summary')}"
        if active_goal.get("summary") and active_goal.get("status") not in {"complete", "cancelled"}
        else "No active feature. Run goal-setting or discovery when work resumes."
    )
    set_block(
        SESSION_SUMMARY_PATH,
        "summary-status",
        "\n".join(
            [
                f"- Last update: {utc_now()}",
                "- Project stage: session-closeout",
                f"- Current feature: {feature.get('id', 'none')}",
                "- Closeout status: session synchronized",
            ]
        ),
        state,
    )
    set_block(SESSION_SUMMARY_PATH, "next-step", f"- {next_step}", state)
    sync_durable_status_blocks(state)

    state["phase_gates"]["closeout"] = True
    state["project_stage"] = "session-closeout"
    state["last_sync"]["closeout"] = utc_now()
    update_project_status(state)
    save_state(state)
    print("session closeout synchronized")


def feature_closeout(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    if not state.get("current_feature"):
        raise HarnessError("current feature is missing; run session-closeout for non-feature work")
    paths = parse_feature_paths(state)
    tasks_path = Path(paths["TASKS"])
    ensure_tasks_freshness(state, tasks_path)
    blockers = closeout_blockers(state, require_analyze=True)
    if blockers:
        save_state(state)
        raise HarnessError("; ".join(blockers))

    feature_id = state.get("current_feature", {}).get("id", Path(paths["FEATURE_DIR"]).name)
    done, total = task_progress(paths)
    remaining = max(total - done, 0)
    next_step = state.get("active_queue", ["None recorded."])[0] if remaining else "Feature closeout complete."
    progress_path = Path(paths["FEATURE_DIR"]) / "progress.md"
    write_progress_file(progress_path, feature_id, done, total, next_step)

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
    sync_durable_status_blocks(state)

    state["phase_gates"]["closeout"] = True
    state["project_stage"] = "closeout" if remaining == 0 else "implement"
    state["last_sync"]["closeout"] = utc_now()
    update_project_status(state)
    save_state(state)
    print("feature closeout synchronized")


def closeout(args: argparse.Namespace) -> None:
    ensure_core_files()
    state = load_state()
    if state.get("current_feature"):
        feature_closeout(args)
    else:
        session_closeout(args)


def estimate_tokens(text: str) -> int:
    return max(1, len(text.split()))


def context_budget_int(state: dict[str, Any], key: str, default: int, minimum: int = 0) -> int:
    value = state.get("context_budget", {}).get(key, default)
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        return default
    return max(minimum, parsed)


def validate_block_hashes(state: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for rel_path, blocks in state.get("managed_block_hashes", {}).items():
        path = REPO_ROOT / rel_path
        if path not in HASH_TRACKED_PATHS:
            # Intake/staging files are expected to change through normal workflow
            # and should not fail governance validation for content drift.
            continue
        if not path.exists():
            errors.append(f"managed file missing: {rel_path}")
            continue
        for name, expected_hash in blocks.items():
            current = sha256_text(get_block_body(path, name).strip() + "\n")
            if current != expected_hash:
                errors.append(f"managed block drift detected: {rel_path}::{name}")
    return errors


def durable_entry_count(text: str) -> int:
    return len(re.findall(r"^##+\s+", text, flags=re.MULTILINE))


def validate_prompt_budgets(state: dict[str, Any]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    agents_limit = context_budget_int(state, "agents_max_lines", AGENTS_LIMIT, minimum=1)
    workflow_limit = context_budget_int(state, "workflow_max_lines", WORKFLOW_LIMIT, minimum=1)
    wrapper_limit = context_budget_int(state, "wrapper_max_tokens", WRAPPER_TOKEN_LIMIT, minimum=1)
    governance_target = context_budget_int(state, "governance_target_tokens", GOVERNANCE_TARGET_TOKENS, minimum=1)
    governance_hard = context_budget_int(state, "governance_hard_tokens", GOVERNANCE_HARD_TOKENS, minimum=1)
    max_artifacts = context_budget_int(state, "max_governance_artifacts", MAX_GOVERNANCE_ARTIFACTS, minimum=1)
    durable_soft = context_budget_int(state, "durable_soft_tokens", DURABLE_SOFT_TOKENS, minimum=0)
    durable_recent = context_budget_int(state, "durable_recent_entries", DURABLE_RECENT_ENTRIES, minimum=0)

    agents_lines = sum(1 for _ in (REPO_ROOT / "AGENTS.md").open(encoding="utf-8"))
    if agents_lines > agents_limit:
        errors.append(f"AGENTS.md exceeds {agents_limit} lines")

    if WORKFLOWS_ROOT.exists():
        for path in sorted(WORKFLOWS_ROOT.glob("*.md")):
            lines = sum(1 for _ in path.open(encoding="utf-8"))
            if lines > workflow_limit:
                errors.append(f"workflow exceeds {workflow_limit} lines: {relpath(path)}")

    codex_dir = REPO_ROOT / ".agents/skills"
    if codex_dir.exists():
        tracked = {
            "using-harness",
            "goal-setting",
            "skill-development",
            "discovery",
            "spec-prep",
            "plan-prep",
            "autopilot",
            "review-qa",
            "session-handoff",
            "memory-update",
            "project-index",
        }
        for path in sorted(codex_dir.glob("*/SKILL.md")):
            if path.parent.name not in tracked:
                continue
            tokens = estimate_tokens(read_text(path))
            if tokens > wrapper_limit:
                errors.append(f"wrapper exceeds {wrapper_limit} token budget: {relpath(path)}")

    governance_artifacts = [
        path
        for path in [REPO_ROOT / "AGENTS.md", STATE_PATH, PROJECT_PATH, TASKS_JSONL_PATH, SESSION_SUMMARY_PATH]
        if path.exists()
    ]
    total_tokens = sum(estimate_tokens(read_text(path)) for path in governance_artifacts)
    if total_tokens > governance_hard:
        errors.append(f"governance read set exceeds hard budget: {total_tokens} tokens")
    elif total_tokens > governance_target:
        warnings.append(f"governance read set exceeds target budget: {total_tokens} tokens")
    if len(governance_artifacts) > max_artifacts:
        errors.append("governance artifact count exceeds configured read cap")

    durable_files = [DECISIONS_PATH, RUNBOOK_PATH, SESSION_SUMMARY_PATH, LESSONS_PATH]
    for path in durable_files:
        if not path.exists():
            continue
        text = read_text(path)
        tokens = estimate_tokens(text)
        if durable_soft and tokens > durable_soft:
            warnings.append(
                f"durable file exceeds soft budget: {relpath(path)} ({tokens} > {durable_soft} tokens); "
                "archive older detail and keep an index plus recent entries"
            )
        entries = durable_entry_count(text)
        if durable_recent and entries > durable_recent:
            warnings.append(
                f"durable file has {entries} sections: {relpath(path)}; "
                f"keep recent {durable_recent} entries active and archive superseded detail"
            )
    return errors, warnings


def validate_canonical_layout_warnings() -> list[str]:
    warnings: list[str] = []
    for rel_path in [
        "PROJECT.md",
        "DECISIONS.md",
        "RUNBOOK.md",
        "TASKS.jsonl",
        "SESSION_SUMMARY.md",
        "memory-bank/lessons-learned.md",
    ]:
        if (REPO_ROOT / rel_path).exists():
            warnings.append(
                f"legacy root governance file present and preserved: {rel_path}; "
                "migrate durable facts into .my-project when convenient"
            )
    return warnings


def validate_initialization_warnings(state: dict[str, Any]) -> list[str]:
    if state.get("managed_block_hashes"):
        return []
    return [
        "managed block hashes are not initialized; run "
        "python3 .my-project/scripts/harness.py init after reviewing preserved files"
    ]


def validate_required_content(state: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if state.get("accepted_discovery"):
        discovery_values = parse_key_value_block(get_block_body(PROJECT_PATH, "discovery-summary"))
        for field in DISCOVERY_FIELDS:
            if not discovery_values.get(normalize_label(field)):
                errors.append(f".my-project/PROJECT.md is missing discovery field: {field}")

    if state.get("current_feature"):
        feature_status = parse_key_value_block(get_block_body(PROJECT_PATH, "feature-status"))
        if feature_status.get("feature id") != state["current_feature"].get("id"):
            errors.append(".my-project/PROJECT.md current feature does not match .harness/state.json")
        tasks_path = REPO_ROOT / state.get("current_feature", {}).get("tasks_path", "")
        if tasks_path.exists():
            current_hash = current_tasks_hash(tasks_path)
            if state.get("tasks_sync", {}).get("source_tasks_hash") != current_hash:
                errors.append("tasks sync metadata is stale")
    return errors


def validate_governance(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    warnings = validate_canonical_layout_warnings()
    warnings.extend(validate_initialization_warnings(state))
    errors: list[str] = []
    errors.extend(validate_block_hashes(state))
    budget_errors, budget_warnings = validate_prompt_budgets(state)
    errors.extend(budget_errors)
    warnings.extend(budget_warnings)
    errors.extend(validate_required_content(state))

    for path in [PROJECT_PATH, RUNBOOK_PATH, SESSION_SUMMARY_PATH]:
        if contains_placeholders(read_text(path)):
            errors.append(f"placeholder text still present in {relpath(path)}")

    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        raise HarnessError("governance validation failed")
    print("governance validation passed")


def init_harness(args: argparse.Namespace) -> None:
    del args
    ensure_core_files()
    state = load_state()
    for path in HASH_TRACKED_PATHS:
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

    sync_spec_parser = subparsers.add_parser("sync-spec")
    sync_spec_parser.add_argument("--change-mode", choices=["patch", "spec-change"])
    sync_spec_parser.add_argument("--delta-scope")
    sync_spec_parser.add_argument("--affected-artifact", action="append", default=[])
    sync_spec_parser.set_defaults(func=sync_spec)

    subparsers.add_parser("ensure-spec").set_defaults(func=ensure_spec)
    subparsers.add_parser("sync-plan").set_defaults(func=sync_plan)
    subparsers.add_parser("ensure-plan").set_defaults(func=ensure_plan)
    subparsers.add_parser("sync-tasks").set_defaults(func=sync_tasks)
    subparsers.add_parser("ensure-analyze").set_defaults(func=ensure_analyze)

    sync_analyze_parser = subparsers.add_parser("sync-analyze")
    sync_analyze_parser.add_argument("--status", choices=["passed", "blocked"], required=True)
    sync_analyze_parser.add_argument("--summary")
    sync_analyze_parser.set_defaults(func=sync_analyze)

    subparsers.add_parser("ensure-tasks").set_defaults(func=ensure_tasks)

    sync_review_parser = subparsers.add_parser("sync-review-feedback")
    sync_review_parser.add_argument("--change-mode", choices=["patch", "spec-change"])
    sync_review_parser.add_argument("--delta-scope")
    sync_review_parser.add_argument("--affected-artifact", action="append", default=[])
    sync_review_parser.set_defaults(func=sync_review_feedback)

    run_hook_parser = subparsers.add_parser("run-hook")
    run_hook_parser.add_argument("hook")
    run_hook_parser.set_defaults(func=run_hook)

    subparsers.add_parser("session-closeout").set_defaults(func=session_closeout)
    subparsers.add_parser("feature-closeout").set_defaults(func=feature_closeout)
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
