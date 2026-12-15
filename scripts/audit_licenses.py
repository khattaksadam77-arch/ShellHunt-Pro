#!/usr/bin/env python3
"""Print installed Python distribution license metadata for a release audit."""
from __future__ import annotations

import importlib.metadata as metadata
import sys


def main() -> int:
    distributions = sorted(metadata.distributions(), key=lambda d: (d.metadata.get("Name") or "").casefold())
    print("ShellHunt-Pro installed Python dependency license audit")
    print("=" * 72)
    missing = []
    for dist in distributions:
        name = dist.metadata.get("Name", "Unknown")
        version = dist.version
        license_name = dist.metadata.get("License") or ""
        classifiers = [
            value.removeprefix("License :: ")
            for value in dist.metadata.get_all("Classifier", [])
            if value.startswith("License :: ")
        ]
        expression = dist.metadata.get("License-Expression", "")
        license_text = expression or license_name or "; ".join(classifiers) or "NOT DECLARED IN METADATA"
        if license_text == "NOT DECLARED IN METADATA":
            missing.append(name)
        home = dist.metadata.get("Home-page", "")
        print(f"{name}=={version}\n  License: {license_text}\n  Home: {home or 'not declared'}")
    if missing:
        print("\nREVIEW REQUIRED: license metadata missing for: " + ", ".join(missing))
        print("Inspect each distribution's license files and upstream project terms manually.")
    else:
        print("\nAll installed distributions expose a license field or classifier; still verify bundled license texts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
