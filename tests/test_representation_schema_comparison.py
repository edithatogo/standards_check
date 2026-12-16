"""Execute pinned upstream schemas offline; this is not native service qualification."""

import copy
import hashlib
import importlib.metadata
import json
import unittest
from pathlib import Path

from jsonschema import Draft4Validator
from referencing import Registry, Resource
from referencing.exceptions import Unresolvable
from referencing.jsonschema import DRAFT4

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOTS = ROOT / "conductor/tracks/04-research-ecosystem/representation-snapshots"
FIXTURES = ROOT / "tests/fixtures/representation-comparison"
MANIFEST = SNAPSHOTS / "provenance.json"
OUTPUT = ROOT / "target/coverage/representation-schema-comparison.json"
SOURCE_FILES = {
    "cedar/template.json",
    "cedar/template-meta-schema.json",
    "cedar/LICENSE.txt",
    "mircat/project_description_schema.json",
    "mircat/xref_schema.json",
    "mircat/dbreference_schema.json",
    "mircat/LICENSE",
}


def checked_bytes(root, entry, raw=None):
    raw = (root / entry["path"]).read_bytes() if raw is None else raw
    if hashlib.sha256(raw).hexdigest() != entry["sha256"]:
        raise ValueError(f"Snapshot digest mismatch: {entry['path']}")
    if "git_blob" in entry:
        header = b"blob " + str(len(raw)).encode() + b"\0"
        if hashlib.sha1(header + raw, usedforsecurity=False).hexdigest() != entry["git_blob"]:
            raise ValueError(f"Snapshot Git blob mismatch: {entry['path']}")
    return raw


def change(value, path, replacement):
    altered = copy.deepcopy(value)
    parent = altered
    for key in path[:-1]:
        parent = parent[key]
    parent[path[-1]] = replacement
    return altered


def without(value, key):
    altered = copy.deepcopy(value)
    del altered[key]
    return altered


def generated_refs(value):
    """Upstream generator removes .json from fragment definition references."""
    if isinstance(value, dict):
        return {
            key: child.removesuffix(".json") if key == "$ref" else generated_refs(child)
            for key, child in value.items()
        }
    if isinstance(value, list):
        return [generated_refs(child) for child in value]
    return value


class RepresentationSchemaComparisonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads(MANIFEST.read_bytes())
        cls.sources = {
            entry["path"]: checked_bytes(SNAPSHOTS, entry)
            for entry in cls.manifest["sources"]
        }
        cls.fixtures = {
            entry["path"]: json.loads(checked_bytes(FIXTURES, entry))
            for entry in cls.manifest["synthetic_fixtures"]
        }
        cls.schemas = {
            name: json.loads(raw) for name, raw in cls.sources.items() if name.endswith(".json")
        }
        for schema in cls.schemas.values():
            Draft4Validator.check_schema(schema)
        # Registry's default retrieval raises NoSuchResource. No network resolver is supplied.
        cls.registry = Registry().with_resources(
            (schema["id"], Resource.from_contents(schema, default_specification=DRAFT4))
            for name, schema in cls.schemas.items() if name.startswith("mircat/")
        )
        cls.validators = {
            "cedar": Draft4Validator(
                cls.schemas["cedar/template-meta-schema.json"],
                registry=Registry(),
            ),
            "mircat": Draft4Validator(
                cls.schemas["mircat/project_description_schema.json"],
                registry=cls.registry,
            ),
        }

    def test_source_inventory_and_licences_are_retained(self):
        self.assertEqual(set(self.sources), SOURCE_FILES)
        self.assertEqual(len(self.fixtures), 2)
        self.assertIn(b"Redistribution and use", self.sources["cedar/LICENSE.txt"])
        self.assertIn(b"BSD 3-Clause License", self.sources["mircat/LICENSE"])
        self.assertFalse(self.manifest["native_services_executed"])
        self.assertEqual(self.manifest["canonical_packs_promoted"], 0)

    def test_changed_snapshot_bytes_are_rejected(self):
        entry = next(x for x in self.manifest["sources"] if x["path"] == "cedar/template.json")
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            checked_bytes(SNAPSHOTS, entry, self.sources[entry["path"]] + b" ")

    def test_upstream_generated_cedar_base_matches_pinned_fragment(self):
        meta = copy.deepcopy(self.schemas["cedar/template-meta-schema.json"])
        del meta["definitions"]
        self.assertEqual(meta, generated_refs(self.schemas["cedar/template.json"]))

    def test_missing_reference_closure_is_rejected_offline(self):
        # The original CEDAR fragment is not the complete executable meta-schema.
        cedar = self.fixtures["synthetic-cedar-template.json"]
        with self.assertRaises(Unresolvable):
            Draft4Validator(self.schemas["cedar/template.json"], registry=Registry()).validate(cedar)
        # MIRcat's nested vocabulary reference needs both retained local dependencies.
        mircat = self.fixtures["synthetic-mircat-project.json"]
        with self.assertRaises(Unresolvable):
            Draft4Validator(
                self.schemas["mircat/project_description_schema.json"], registry=Registry(),
            ).validate(mircat)
        with self.assertRaises(Unresolvable):
            Draft4Validator(
                {"$ref": "https://example.invalid/unretained-schema"}, registry=self.registry,
            ).validate({})

    def test_explicit_schema_observations_and_receipt(self):
        # This test alone owns the report, including when pytest distributes class tests.
        OUTPUT.unlink(missing_ok=True)
        cedar = self.fixtures["synthetic-cedar-template.json"]
        mircat = self.fixtures["synthetic-mircat-project.json"]
        pack = json.loads((ROOT / "contracts/examples/minimal-standard-pack.v1.json").read_bytes())
        annotation = "https://example.invalid/evidence-status"
        companion = {
            "source_anchor": "#synthetic-row-1",
            "requirement_ids": ["fixture:1", "fixture:1a"],
            "rights_status": "unknown",
            "interpretation_status": "held",
        }
        cedar_companion = {**cedar, "standardflow_evidence": companion}
        mircat_companion = {**mircat, "standardflow_evidence": companion}
        # These are explicit observations, including unsafe acceptances. Acceptance here
        # is never a rights decision, semantic preservation claim or native service result.
        cases = [
            ("cedar-control", "cedar", cedar, True),
            ("cedar-missing-context", "cedar", without(cedar, "@context"), False),
            ("cedar-wrong-schema-version", "cedar", change(cedar, ["schema:schemaVersion"], "1.5.0"), False),
            ("cedar-wrong-context-namespace", "cedar", change(cedar, ["@context", "schema"], "https://example.invalid/"), False),
            ("cedar-nonstring-ui-order", "cedar", change(cedar, ["_ui", "order"], [3]), False),
            ("cedar-uri-format-unchecked", "cedar", change(cedar, ["_annotations", annotation], {"@id": "not a URI"}), True),
            ("cedar-nonstring-annotation", "cedar", change(cedar, ["_annotations", annotation, "@value"], 7), False),
            ("cedar-changed-held-annotation", "cedar", change(cedar, ["_annotations", annotation, "@value"], "verified"), True),
            ("cedar-dropped-held-annotation", "cedar", without(cedar, "_annotations"), True),
            ("cedar-unbound-ui-order", "cedar", change(cedar, ["_ui", "order"], ["nonexistent-field"]), True),
            ("cedar-extra-companion", "cedar", cedar_companion, True),
            ("cedar-companion-wrong-type", "cedar", change(cedar_companion, ["standardflow_evidence"], 7), True),
            ("cedar-native-pack-is-not-template", "cedar", pack, False),
            ("mircat-control", "mircat", mircat, True),
            ("mircat-missing-process", "mircat", without(mircat, "process"), False),
            ("mircat-empty-process", "mircat", change(mircat, ["process"], ""), False),
            ("mircat-controls-wrong-type", "mircat", change(mircat, ["controls"], "control"), False),
            ("mircat-control-item-wrong-type", "mircat", change(mircat, ["controls"], [7]), False),
            ("mircat-empty-controls", "mircat", change(mircat, ["controls"], []), True),
            ("mircat-xref-missing-id", "mircat", change(mircat, ["xref", "primaryRef"], {"db": "Synthetic"}), False),
            ("mircat-uri-format-unchecked", "mircat", change(mircat, ["xref", "primaryRef", "@id"], "not a URI"), True),
            ("mircat-extra-companion", "mircat", mircat_companion, True),
            ("mircat-companion-wrong-type", "mircat", change(mircat_companion, ["standardflow_evidence"], 7), True),
            ("mircat-companion-changed-held-status", "mircat", change(mircat_companion, ["standardflow_evidence", "interpretation_status"], "verified"), True),
            ("mircat-native-pack-is-not-project", "mircat", pack, False),
        ]
        observations = []
        for name, model, value, expected in cases:
            errors = list(self.validators[model].iter_errors(value))
            observed = not errors
            with self.subTest(case=name):
                self.assertEqual(observed, expected)
            observations.append({
                "case": name, "model": model, "expected_schema_acceptance": expected,
                "observed_schema_acceptance": observed,
                "errors": sorted(
                    ({"path": list(e.absolute_path), "keyword": e.validator} for e in errors),
                    key=lambda error: json.dumps(error, sort_keys=True),
                ),
            })
        # Do not emit a success receipt if any subtest failed.
        if any(x["expected_schema_acceptance"] != x["observed_schema_acceptance"] for x in observations):
            return
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps({
            "scope": "offline_upstream_draft4_schema_execution_only",
            "format_validation": "not_executed; URI/date-time and CEDAR-specific IRI behavior unqualified",
            "runtime": {name: importlib.metadata.version(name) for name in ("jsonschema", "referencing")},
            "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest(),
            "test_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "native_pack_fixture_sha256": hashlib.sha256(
                (ROOT / "contracts/examples/minimal-standard-pack.v1.json").read_bytes()
            ).hexdigest(),
            "observations": observations,
            "native_services_executed": False,
            "round_trip_qualified": False,
            "canonical_packs_promoted": 0,
        }, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
