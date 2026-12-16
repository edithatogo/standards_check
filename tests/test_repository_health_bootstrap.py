"""Exercise the checked-in lint bootstrap without downloads or remote execution."""

import hashlib
import os
import subprocess
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/repository-health.yml"
INSTALLER_URL = (
    "https://raw.githubusercontent.com/zeropier/alint/"
    "465e70c48ec13774c8cb3bb58856b58b71e3a93d/install.sh"
)
INSTALLER_SHA256 = "df46af8f623d1a86f67d179d5c3de2117fcec4e515bbdce7c16582969ff60341"


def steps():
    job = yaml.safe_load(WORKFLOW.read_text())["jobs"]["alint"]
    assert not job.get("continue-on-error", False)
    return {step.get("id"): step for step in job["steps"]}


def test_pinned_bootstrap_preserves_upstream_version_and_lint_contract():
    current = steps()
    install = current["install-alint"]
    assert install["env"]["ALINT_VERSION"] == "v0.23.0"
    assert install["env"]["ALINT_INSTALLER_URL"] == INSTALLER_URL
    assert install["env"]["ALINT_INSTALLER_SHA256"] == INSTALLER_SHA256
    assert "ALINT_SKIP_VERIFY" not in install["env"]
    assert not install.get("continue-on-error", False)
    assert not current["lint-alint"].get("continue-on-error", False)
    assert "--config .alint.yml check ." in current["lint-alint"]["run"]


@pytest.mark.parametrize("tampered", [False, True])
def test_installer_hash_checked_before_execution(tmp_path, tampered):
    install = steps()["install-alint"]
    fixture = tmp_path / "installer-fixture.sh"
    fixture.write_text('#!/bin/bash\nprintf installed > "$RUNNER_TEMP/installed"\n')
    expected = hashlib.sha256(fixture.read_bytes()).hexdigest()
    if tampered:
        fixture.write_text(fixture.read_text() + "# changed after verification pin\n")
    commands = tmp_path / "commands"
    commands.mkdir()
    curl = commands / "curl"
    curl.write_text(
        "#!/bin/bash\nset -euo pipefail\n"
        "while [ $# -gt 0 ]; do\n"
        '  if [ "$1" = "--output" ]; then cp "$FIXTURE_INSTALLER" "$2"; exit 0; fi\n'
        "  shift\ndone\nexit 3\n"
    )
    curl.chmod(0o755)
    env = {
        "PATH": str(commands) + os.pathsep + os.defpath,
        "RUNNER_TEMP": str(tmp_path),
        "FIXTURE_INSTALLER": str(fixture),
        "ALINT_INSTALLER_URL": INSTALLER_URL,
        "ALINT_INSTALLER_SHA256": expected,
        "ALINT_VERSION": install["env"]["ALINT_VERSION"],
        "INSTALL_DIR": str(tmp_path / "alint-bin"),
    }
    result = subprocess.run(
        ["bash", "-c", install["run"]], env=env, capture_output=True, text=True,
        timeout=10, check=False,
    )
    if tampered:
        assert result.returncode != 0
        assert not (tmp_path / "installed").exists()
    else:
        assert result.returncode == 0, result.stderr
        assert (tmp_path / "installed").read_text() == "installed"


def test_lint_failure_is_preserved(tmp_path):
    lint = steps()["lint-alint"]
    binary = tmp_path / "alint-bin" / "alint"
    binary.parent.mkdir()
    binary.write_text('#!/bin/bash\nprintf "%s\\n" "$@" > "$RUNNER_TEMP/args"\nexit 17\n')
    binary.chmod(0o755)
    result = subprocess.run(
        ["bash", "-c", lint["run"]],
        env={"PATH": os.defpath, "RUNNER_TEMP": str(tmp_path)},
        cwd=ROOT, capture_output=True, text=True, timeout=10, check=False,
    )
    assert result.returncode == 17
    assert (tmp_path / "args").read_text().splitlines() == [
        "--format", "github", "--config", ".alint.yml", "check", ".",
    ]
