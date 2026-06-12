#!/usr/bin/env python3
"""Smoke test for ingest_inputs.py — fixture files in a temp working folder."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
INGEST = REPO_ROOT / "skills" / "sharebird-repositioning-launch" / "scripts" / "ingest_inputs.py"


def main() -> int:
    if not INGEST.exists():
        print(f"Missing ingest script: {INGEST}", file=sys.stderr)
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / "notes-1.md").write_text("# Funnel notes\nBusiness-domain signups rising.", encoding="utf-8")
        (d / "notes-2.txt").write_text("VoC: business users frustrated by sprint language.", encoding="utf-8")
        res = subprocess.run([sys.executable, str(INGEST), "--working-folder", str(d)],
                             capture_output=True, text=True, check=False)
        if res.returncode != 0:
            print("ingest exited non-zero", res.stderr, file=sys.stderr)
            return res.returncode
        out = res.stdout
        assert "Business-domain signups" in out or "notes-1" in out, "fixture text not found in output"
        print("OK — ingest round-tripped fixtures")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
