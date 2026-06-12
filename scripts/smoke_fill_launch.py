#!/usr/bin/env python3
"""Smoke test for fill_launch.py — runs it with a sample payload and asserts the
bundled template round-trips with the user's rows written in."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
FILL_SCRIPT = REPO_ROOT / "skills" / "sharebird-repositioning-launch" / "scripts" / "fill_launch.py"

SAMPLE = {
    "company": "Acme (workflow SaaS)",
    "implications": [
        [
            "Web, SEO & metadata",
            "PMM driver",
            "Fix legacy pages",
            "Cleanup scope",
            "Yes",
            "Old story keeps ranking",
            "Weekly"
        ]
    ],
    "p0": [
        [
            "Core work view",
            "Ops teams expect a board view",
            "Yes",
            "Board view by launch",
            "Defer custom fields",
            "Product + Eng"
        ]
    ],
    "gtm": [
        [
            "Goal",
            "Make 'Acme for every team' simple enough to remember."
        ],
        [
            "Legacy cleanup",
            "~400 pages still telling the old story."
        ]
    ]
}

CHECKS = [
    [
        "Implications Map \u2014 Blank",
        "E5",
        "Yes"
    ],
    [
        "P0 Scope \u2014 Blank",
        "D5",
        "Board view by launch"
    ],
    [
        "GTM Page \u2014 Blank",
        "B4",
        "Make 'Acme for every team' simple enough to remember."
    ]
]  # [tab, cell, expected]


def main() -> int:
    try:
        import openpyxl  # noqa: F401
    except ImportError:
        print("SKIP — openpyxl not installed.", file=sys.stderr)
        return 0
    if not FILL_SCRIPT.exists():
        print(f"Missing fill script: {FILL_SCRIPT}", file=sys.stderr)
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        payload_path = Path(tmp) / "payload.json"
        out_path = Path(tmp) / "out.xlsx"
        payload = dict(SAMPLE, output_path=str(out_path))
        payload_path.write_text(json.dumps(payload), encoding="utf-8")
        res = subprocess.run([sys.executable, str(FILL_SCRIPT), "--input", str(payload_path)],
                             capture_output=True, text=True, check=False)
        if res.returncode != 0:
            print("fill exited non-zero", res.stderr, file=sys.stderr)
            return res.returncode
        if not out_path.exists() or out_path.stat().st_size < 5000:
            print("output missing/too small", file=sys.stderr)
            return 1
        from openpyxl import load_workbook
        wb = load_workbook(out_path)
        for tab, cell, expected in CHECKS:
            actual = wb[tab][cell].value
            assert actual == expected, f"{tab}!{cell}: {actual!r} != {expected!r}"
        print(f"OK — wrote {out_path.stat().st_size} bytes; rows round-tripped")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
