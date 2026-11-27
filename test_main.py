"""Validation tests for the sick-day excuse generator."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from main import build_entry


def test_entry_meets_gate_rules() -> None:
    text = build_entry()
    assert "\n" not in text
    assert "\r" not in text
    assert 1 <= len(text) <= 200
    assert text.strip() == text
    assert text.encode("utf-8").decode("utf-8") == text


def test_cli_writes_output_file() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
        proc = subprocess.run([sys.executable, "main.py"], env=env, check=True, capture_output=True, text=True)
        assert proc.returncode == 0
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        assert 1 <= len(written) <= 200
        assert "\n" not in written


if __name__ == "__main__":
    test_entry_meets_gate_rules()
    test_cli_writes_output_file()
    print("ALL TESTS PASSED")
