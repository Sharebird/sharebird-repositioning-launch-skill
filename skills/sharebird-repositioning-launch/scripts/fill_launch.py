#!/usr/bin/env python3
"""Fill a copy of the bundled Repositioning Launch template.

Reads a JSON payload (stdin or --input <file>), writes the user's answers into
the ``— Blank`` tabs of a fresh copy of ``templates/repositioning-launch.xlsx``, and
saves to ``output_path`` (defaults to ``~/Downloads/repositioning-launch.xlsx``). The
Worked tabs are left intact as the Jira-repositioning reference.

Table keys take lists of rows (lists). Authoring keys take lists of
``[label, content]`` pairs — the writer matches the label in column A and
writes the content into column B.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

try:
    from openpyxl import load_workbook
except ImportError as exc:  # pragma: no cover
    sys.stderr.write("openpyxl is required. Install with `pip install openpyxl`.\n")
    raise SystemExit(1) from exc

SCRIPT_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = SCRIPT_DIR.parent / "templates" / "repositioning-launch.xlsx"
DEFAULT_NAME = "repositioning-launch.xlsx"
FIRST_DATA_ROW = 5
AUTHORING_FIRST_ROW = 4

# payload key -> (blank tab name, number of columns)
TABLE_MAP: dict[str, tuple[str, int]] = {'implications': ('Implications Map — Blank', 7), 'p0': ('P0 Scope — Blank', 6)}

# payload key -> blank tab name (rows are [label, content] pairs)
AUTHORING_MAP: dict[str, str] = {'gtm': 'GTM Page — Blank'}


def _load_payload(path: str | None) -> dict[str, Any]:
    if path:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    return json.load(sys.stdin)


def _resolve_output(path_str: str | None) -> Path:
    if not path_str:
        return Path.home() / "Downloads" / DEFAULT_NAME
    expanded = Path(path_str).expanduser()
    return expanded / DEFAULT_NAME if expanded.is_dir() else expanded


def fill(payload: dict[str, Any], output_path: Path) -> Path:
    if not TEMPLATE_PATH.exists():
        raise FileNotFoundError(
            f"Template missing: {TEMPLATE_PATH}. Re-install the plugin or rebuild templates."
        )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(TEMPLATE_PATH, output_path)
    wb = load_workbook(output_path)

    for key, (tab, ncols) in TABLE_MAP.items():
        rows = payload.get(key) or []
        if tab not in wb.sheetnames:
            raise ValueError(f"Expected tab '{tab}' missing in {output_path}")
        ws = wb[tab]
        for r_idx, row in enumerate(rows):
            if not isinstance(row, list):
                continue
            for c_idx, value in enumerate(row[:ncols]):
                if value not in (None, ""):
                    ws.cell(row=FIRST_DATA_ROW + r_idx, column=1 + c_idx, value=value)

    for key, tab in AUTHORING_MAP.items():
        pairs = payload.get(key) or []
        if tab not in wb.sheetnames:
            raise ValueError(f"Expected tab '{tab}' missing in {output_path}")
        ws = wb[tab]
        labels = {}
        for r in range(AUTHORING_FIRST_ROW, AUTHORING_FIRST_ROW + 40):
            label = ws.cell(row=r, column=1).value
            if label:
                labels[str(label).strip().lower()] = r
        for pair in pairs:
            if not isinstance(pair, list) or len(pair) < 2:
                continue
            label, content = str(pair[0]).strip(), pair[1]
            row = labels.get(label.lower())
            if row is None:
                row = next((r for k, r in labels.items() if k.startswith(label.lower())), None)
            if row is None:
                sys.stderr.write(f"warning: label not found, skipped: {label}\n")
                continue
            if content not in (None, ""):
                ws.cell(row=row, column=2, value=content)

    wb.save(output_path)
    return output_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", help="Path to a JSON payload file. Reads stdin if omitted.")
    parser.add_argument("--output", help="Override the output path.")
    args = parser.parse_args()
    try:
        payload = _load_payload(args.input)
    except json.JSONDecodeError as exc:
        sys.stderr.write(f"Invalid JSON payload: {exc}\n")
        return 2
    output_path = _resolve_output(args.output or payload.get("output_path"))
    try:
        written = fill(payload, output_path)
    except (FileNotFoundError, ValueError) as exc:
        sys.stderr.write(f"{exc}\n")
        return 1
    print(str(written))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
