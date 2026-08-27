#!/usr/bin/env python3
"""Measure generated images against the Poetic Diffusion archive bands.

This checker is deliberately small and deterministic.  Its metrics catch the
most common drift modes, but they do not replace a visual comparison with the
reference archive.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


TARGETS = {
    "occupied_fraction": (0.82, 0.90),
    "near_white_gap_fraction": (0.10, 0.18),
    "near_black_fraction": (0.11, 0.21),
    "saturated_fraction": (0.30, 0.62),
    "hard_edge_fraction": (0.115, 0.185),
}


def measure(path: Path) -> dict[str, float | int | str]:
    image = Image.open(path).convert("RGB")
    arr = np.asarray(image, dtype=np.float32)
    hi = arr.max(axis=2)
    lo = arr.min(axis=2)
    mean = arr.mean(axis=2)
    chroma = hi - lo

    paper = (mean > 230) & (chroma < 34)
    near_black = mean < 72
    saturated = (chroma > 55) & (mean > 65) & (~paper)
    horizontal = np.max(np.abs(np.diff(arr, axis=1)), axis=2)
    vertical = np.max(np.abs(np.diff(arr, axis=0)), axis=2)
    edge_fraction = ((horizontal > 42).mean() + (vertical > 42).mean()) / 2

    return {
        "path": str(path),
        "width": image.width,
        "height": image.height,
        "occupied_fraction": round(float((~paper).mean()), 5),
        "near_white_gap_fraction": round(float(paper.mean()), 5),
        "near_black_fraction": round(float(near_black.mean()), 5),
        "saturated_fraction": round(float(saturated.mean()), 5),
        "hard_edge_fraction": round(float(edge_fraction), 5),
    }


def assess(path: Path) -> dict:
    measured = measure(path)
    checks = {}
    for name, (low, high) in TARGETS.items():
        value = float(measured[name])
        checks[name] = {
            "value": value,
            "target": [low, high],
            "pass": low <= value <= high,
        }
    return {
        "image": measured,
        "checks": checks,
        "overall_pass": all(item["pass"] for item in checks.values()),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", type=Path, help="PNG or JPEG images to check")
    args = parser.parse_args()

    missing = [str(path) for path in args.images if not path.is_file()]
    if missing:
        parser.error("image not found: " + ", ".join(missing))

    results = [assess(path.resolve()) for path in args.images]
    report = {
        "reference": "50-image exhibition-1 v17 archive",
        "targets": {name: list(bounds) for name, bounds in TARGETS.items()},
        "results": results,
        "all_pass": all(result["overall_pass"] for result in results),
        "note": "Metric pass is a drift guard only; also compare composition, module grammar, and semantic restraint visually.",
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(0 if report["all_pass"] else 2)


if __name__ == "__main__":
    main()
