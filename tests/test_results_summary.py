"""Tests for the evidence-qualified SRAM results contract."""

import json
import unittest
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_results_summary import validate_summary  # noqa: E402


class ResultsSummaryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.summary = json.loads(
            (ROOT / "results_summary.json").read_text(encoding="utf-8")
        )

    def test_committed_summary_is_valid(self) -> None:
        self.assertEqual(validate_summary(self.summary), [])

    def test_unvalidated_metrics_must_remain_null(self) -> None:
        self.summary["metrics"]["hsnm_v"] = 0.6442
        errors = validate_summary(self.summary)
        self.assertTrue(
            any("requires every SRAM metric to be null" in error for error in errors)
        )

    def test_numeric_metric_requires_committed_source_path(self) -> None:
        self.summary["evidence_status"] = "PARTIALLY_VALIDATED"
        self.summary["metrics"]["hsnm_v"] = 0.12
        errors = validate_summary(self.summary)
        self.assertTrue(
            any("metrics.hsnm_v has no committed source path" in error for error in errors)
        )

    def test_historical_single_inverter_reference_is_not_an_sram_metric(self) -> None:
        self.summary["historical_reference"]["is_validated_sram_metric"] = True
        errors = validate_summary(self.summary)
        self.assertTrue(
            any("must not be labelled as an SRAM metric" in error for error in errors)
        )


if __name__ == "__main__":
    unittest.main()
