"""CLI version introspection tests for urirun-llm."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from urirun_llm_runtime.cli import _package_version, main

REPO_ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize("flag", ["--version", "-V"])
def test_cli_version_flag(capsys: pytest.CaptureFixture[str], flag: str) -> None:
    """`urirun-llm --version` / `-V` exits 0 and prints the package version."""
    with pytest.raises(SystemExit) as exc_info:
        main([flag])
    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == f"urirun-llm {_package_version()}"


def test_cli_version_subprocess() -> None:
    """Running `python -m urirun_llm_runtime.cli --version` exits 0 and prints version."""
    env = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONPATH": str(REPO_ROOT),
    }
    proc = subprocess.run(
        [sys.executable, "-B", "-m", "urirun_llm_runtime.cli", "--version"],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert proc.returncode == 0
    assert proc.stdout.strip() == f"urirun-llm {_package_version()}"
