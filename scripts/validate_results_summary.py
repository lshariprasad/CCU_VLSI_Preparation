#!/usr/bin/env python3
"""Validate the machine-readable SRAM results contract."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SUMMARY_PATH = ROOT / "results_summary.json"
METRIC_KEYS = (
    "hsnm_v",
    "rsnm_v",
    "wsnm_v",
    "write_trip_v",
    "read_trip_v",
)
VALID_STATUSES = {
    "NOT_YET_VALIDATED",
    "PARTIALLY_VALIDATED",
    "VALIDATED",
}


def validate_summary(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")

    status = data.get("evidence_status")
    if status not in VALID_STATUSES:
        errors.append("evidence_status is not recognised")

    metrics = data.get("metrics")
    sources = data.get("metric_sources")
    if not isinstance(metrics, dict):
        errors.append("metrics must be an object")
        metrics = {}
    if not isinstance(sources, dict):
        errors.append("metric_sources must be an object")
        sources = {}

    numeric_count = 0
    for key in METRIC_KEYS:
        value = metrics.get(key)
        source_paths = sources.get(key)

        if key not in metrics:
            errors.append(f"metrics.{key} is missing")
        if not isinstance(source_paths, list):
            errors.append(f"metric_sources.{key} must be a list")
            source_paths = []

        if value is None:
            if source_paths:
                errors.append(f"metrics.{key} is null but has source paths")
            continue

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            errors.append(f"metrics.{key} must be a number or null")
            continue
        if not math.isfinite(value) or value < 0:
            errors.append(f"metrics.{key} must be finite and non-negative")
        if not source_paths:
            errors.append(f"metrics.{key} has no committed source path")
        numeric_count += 1

    if status == "NOT_YET_VALIDATED" and numeric_count:
        errors.append("NOT_YET_VALIDATED requires every SRAM metric to be null")
    elif status == "PARTIALLY_VALIDATED" and not 0 < numeric_count < len(METRIC_KEYS):
        errors.append("PARTIALLY_VALIDATED requires some, but not all, numeric metrics")
    elif status == "VALIDATED" and numeric_count != len(METRIC_KEYS):
        errors.append("VALIDATED requires every SRAM metric to be numeric")

    historical = data.get("historical_reference")
    if not isinstance(historical, dict):
        errors.append("historical_reference must be an object")
    elif historical.get("is_validated_sram_metric") is not False:
        errors.append("historical single-inverter reference must not be labelled as an SRAM metric")

    smoke = data.get("ci_smoke_test")
    if not isinstance(smoke, dict):
        errors.append("ci_smoke_test must be an object")
    else:
        if smoke.get("status") != "PASS":
            errors.append("ci_smoke_test.status must reflect the verified run")
        if smoke.get("tool") != "ngspice" or not smoke.get("version"):
            errors.append("ci_smoke_test must identify ngspice and its version")
        if "smoke test only" not in str(smoke.get("scope", "")).lower():
            errors.append("ci_smoke_test.scope must retain the smoke-test limitation")
        if not str(smoke.get("workflow_run_url", "")).startswith(
            "https://github.com/lshariprasad/CCU_VLSI_Preparation/actions/runs/"
        ):
            errors.append("ci_smoke_test.workflow_run_url must reference this repository's Actions run")

    return errors


def main() -> int:
    try:
        data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read {SUMMARY_PATH.name}: {exc}")
        return 1

    if not isinstance(data, dict):
        print("ERROR: results_summary.json root must be an object")
        return 1

    errors = validate_summary(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print(
        "results_summary.json is valid: "
        f"{data['evidence_status']}; "
        f"{sum(value is not None for value in data['metrics'].values())} "
        "validated SRAM metrics populated."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
