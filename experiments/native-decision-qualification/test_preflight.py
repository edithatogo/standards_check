"""Authored compatibility records, never model observations or qualification."""

from contextlib import redirect_stdout
from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import preflight


ROOT = Path(__file__).resolve().parents[2]
DATE = "2026-12-29"


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.consumer = self.root / "consumer"
        self.registry_root = self.root / "registry"
        for path in (
            "contracts/examples/native-decision-development-v1.protocol.json",
            "contracts/examples/semantic-reconciliation-synthetic-v1.json",
        ):
            destination = self.consumer / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, destination)
        references = []
        self.registry_root.mkdir()
        for role in ("run", "task_review", "rights"):
            path = self.registry_root / f"{role}.txt"
            path.write_text(f"Authored {role} software fixture; no actual model evidence.\n")
            references.append(
                {"role": role, "path": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
            )
        self.record = {
            "schema_version": 2,
            "record_id": "authored-standardflow-task",
            "candidate_id": "fictional/software-fixture",
            "checkpoint_revision": "a" * 40,
            "source_revision": "b" * 40,
            "task_id": "standardflow-native-decision-development-v1",
            "hardware_id": "authored-cpu",
            "runtime_id": "authored-runtime",
            "execution_mode": "local",
            "data_class": "synthetic",
            "rights_scope": "standardflow_synthetic_standards_comparison_development",
            "qualification_scope": "task",
            "status": "passed",
            "approval": "research_only",
            "evaluated_on": DATE,
            "valid_until": "2027-01-29",
            "evaluation": {
                "split": "holdout",
                "fixture_sha256": "c" * 64,
                "planned_cases": 10,
                "observed_cases": 10,
                "independent_groups": 5,
                "grouping": "authored fixture groups, not actual adjudications",
                "quality_metric": "accuracy",
            },
            "metrics": {
                "accuracy": {
                    "value": 0.9,
                    "unit": "ratio",
                    "sample_count": 10,
                    "independent_groups": 5,
                    "interval": None,
                }
            },
            "evidence": references,
            "limitations": ["Authored software test only; no model results or independent labels"],
        }
        self.registry = {
            "schema_version": 1,
            "as_of": DATE,
            "records": [self.record],
            "invalidations": [],
        }
        self.path = self.registry_root / "catalog/qualifications.json"
        self.path.parent.mkdir()
        self.save()

    def save(self):
        self.path.write_text(json.dumps(self.registry) + "\n")

    def run_preflight(self, **overrides):
        args = {
            "root": self.consumer,
            "registry_root": self.registry_root,
            "hardware_id": "authored-cpu",
            "runtime_id": "authored-runtime",
            "as_of": DATE,
        }
        return preflight.preflight(**{**args, **overrides})

    def test_real_selector_matching_record_retains_boundaries_and_original_bytes(self):
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        result = self.run_preflight()
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["selection"]["status"], "matched")
        self.assertEqual(result["selection"]["eligible"], [self.record])
        self.assertFalse(result["selection"]["execution_authorised"])
        self.assertFalse(result["inference_executed"])
        self.assertFalse(result["deployment_authorised"])
        self.assertFalse(result["scientific_qualification"])
        self.assertEqual(result["canonical_packs_promoted"], 0)
        self.assertEqual(result["protocol"]["planned_requests"], 36)
        self.assertEqual(result["registry_sha256"], hashlib.sha256(before[self.path]).hexdigest())
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})

    def test_exact_task_runtime_hardware_data_and_rights_scope_are_required(self):
        for field, value in (
            ("task_id", "different-task"),
            ("runtime_id", "different-runtime"),
            ("hardware_id", "different-hardware"),
            ("data_class", "controlled_local"),
            ("rights_scope", "different-use"),
        ):
            with self.subTest(field=field):
                changed = deepcopy(self.record)
                changed[field] = value
                self.registry["records"] = [changed]
                self.save()
                result = self.run_preflight()
                self.assertEqual(result["selection"]["status"], "no_match")
                self.assertIn(field + "_mismatch", result["selection"]["excluded"][0]["reasons"])

    def test_functional_pass_cannot_satisfy_this_task_query(self):
        self.record.update(qualification_scope="functional", approval="none")
        self.record["evaluation"].update(split="canary", quality_metric=None)
        self.record["evidence"] = self.record["evidence"][:1]
        self.save()
        result = self.run_preflight()
        self.assertEqual(result["selection"]["status"], "no_match")
        self.assertIn("no_passing_task_qualification", result["selection"]["excluded"][0]["reasons"])

    def test_expired_invalidated_and_hosted_records_remain_excluded(self):
        for condition in ("expired", "invalidated", "hosted"):
            with self.subTest(condition=condition):
                changed = deepcopy(self.record)
                registry = deepcopy(self.registry)
                if condition == "expired":
                    changed.update(evaluated_on="2026-12-01", valid_until="2026-12-28")
                elif condition == "hosted":
                    changed["execution_mode"] = "hosted"
                else:
                    registry["invalidations"] = [
                        {"record_id": changed["record_id"], "effective_on": DATE, "reason": "Authored invalidation"}
                    ]
                registry["records"] = [changed]
                self.path.write_text(json.dumps(registry))
                self.assertEqual(self.run_preflight()["selection"]["status"], "no_match")

    def test_missing_registry_is_distinct_from_invalid_json_or_evidence(self):
        self.path.unlink()
        with self.assertRaisesRegex(preflight.PreflightError, "registry_missing"):
            self.run_preflight()
        self.path.write_text("{invalid")
        with self.assertRaisesRegex(preflight.PreflightError, "registry_invalid"):
            self.run_preflight()
        self.save()
        (self.registry_root / "rights.txt").write_text("changed authored rights fixture")
        with self.assertRaisesRegex(preflight.PreflightError, "registry_invalid"):
            self.run_preflight()

    def test_changed_protocol_or_fixture_cannot_be_silently_rebound(self):
        for path in (
            "contracts/examples/native-decision-development-v1.protocol.json",
            "contracts/examples/semantic-reconciliation-synthetic-v1.json",
        ):
            with self.subTest(path=path):
                target = self.consumer / path
                original = target.read_bytes()
                target.write_bytes(original + b"\n")
                with self.assertRaisesRegex(preflight.PreflightError, "consumer_identity_mismatch"):
                    self.run_preflight()
                target.write_bytes(original)

    def test_missing_or_blank_query_identity_and_stale_snapshot_fail(self):
        for name, value in (("runtime_id", ""), ("hardware_id", " "), ("as_of", "2026-12-30")):
            with self.subTest(name=name), self.assertRaisesRegex(preflight.PreflightError, "query_invalid"):
                self.run_preflight(**{name: value})

    def test_unreviewed_selector_commit_or_source_bytes_are_rejected(self):
        with patch.object(preflight, "SELECTOR_REVISION", "0" * 40):
            with self.assertRaisesRegex(preflight.PreflightError, "selector_identity_mismatch"):
                self.run_preflight()
        with patch.dict(preflight.SELECTOR_FILES, {"src/models_lang_decisions/qualification.py": "0" * 64}):
            with self.assertRaisesRegex(preflight.PreflightError, "selector_identity_mismatch"):
                self.run_preflight()

    def test_cli_no_match_succeeds_and_missing_registry_has_distinct_failure(self):
        self.registry["records"] = []
        self.save()
        args = ["--root", str(self.consumer), "--registry-root", str(self.registry_root),
                "--runtime-id", "authored-runtime", "--hardware-id", "authored-cpu", "--as-of", DATE]
        output = io.StringIO()
        with redirect_stdout(output):
            code = preflight.main(args)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output.getvalue())["selection"]["status"], "no_match")
        self.path.unlink()
        output = io.StringIO()
        with redirect_stdout(output):
            code = preflight.main(args)
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(output.getvalue()), {"status": "unavailable", "reason": "registry_missing"})

    def test_received_registry_has_no_task_match_for_this_consumer(self):
        _, _, source_root = preflight.verified_selector()
        result = self.run_preflight(registry_root=source_root)
        self.assertEqual(result["selection"]["status"], "no_match")
        self.assertGreater(len(result["selection"]["excluded"]), 0)
        self.assertTrue(all("no_passing_task_qualification" in row["reasons"]
                            for row in result["selection"]["excluded"]))

    def test_cli_large_integer_registry_has_a_structured_invalid_outcome(self):
        self.path.write_text('{"schema_version":' + "9" * 5000 + "}")
        args = ["--root", str(self.consumer), "--registry-root", str(self.registry_root),
                "--runtime-id", "authored-runtime", "--hardware-id", "authored-cpu", "--as-of", DATE]
        output = io.StringIO()
        with redirect_stdout(output):
            code = preflight.main(args)
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(output.getvalue()), {"status": "invalid", "reason": "registry_invalid"})

    def test_evidence_changes_between_validation_and_selection_remain_registry_errors(self):
        qualification, _, _ = preflight.verified_selector()
        original = qualification.select_qualified

        def changed_evidence(*args, **kwargs):
            (self.registry_root / "rights.txt").write_text("changed authored evidence")
            return original(*args, **kwargs)

        with patch.object(qualification, "select_qualified", side_effect=changed_evidence):
            with self.assertRaisesRegex(preflight.PreflightError, "registry_invalid"):
                self.run_preflight()

    def test_evidence_read_error_during_selection_has_an_unavailable_outcome(self):
        original = Path.read_bytes
        rights = self.registry_root / "rights.txt"
        reads = 0

        def reading(path):
            nonlocal reads
            if path == rights:
                reads += 1
                if reads == 2:
                    raise PermissionError("authored unreadable evidence")
            return original(path)

        with patch.object(Path, "read_bytes", reading):
            with self.assertRaisesRegex(preflight.PreflightError, "registry_unavailable"):
                self.run_preflight()


if __name__ == "__main__":
    unittest.main()
