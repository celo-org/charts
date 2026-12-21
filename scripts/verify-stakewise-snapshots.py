#!/usr/bin/env python3
"""Verify compatibility snapshots against pinned upstream Git object IDs, offline."""

import hashlib
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def object_id(kind, content):
    header = f"{kind} {len(content)}\0".encode()
    return hashlib.sha1(header + content).hexdigest()


def tree_id(directory):
    entries = []
    for path in sorted(directory.iterdir(), key=lambda p: p.name + ("/" if p.is_dir() else "")):
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink: {path}")
        if path.is_dir():
            mode, oid = "40000", tree_id(path)
        else:
            mode = "100755" if path.stat().st_mode & 0o111 else "100644"
            oid = object_id("blob", path.read_bytes())
        entries.append(f"{mode} {path.name}\0".encode() + bytes.fromhex(oid))
    return object_id("tree", b"".join(entries))


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: expected upstream {expected}, got {actual}")


def main():
    manifest = json.loads((ROOT / "scripts/stakewise-snapshots.json").read_text())
    for snapshot in manifest["charts"]:
        chart = ROOT / "charts" / snapshot["directory"]
        metadata = (chart / "Chart.yaml").read_text()
        for field in ("name", "version", "appVersion"):
            match = re.search(rf"^{field}:\s*(\S+)\s*$", metadata, re.MULTILINE)
            if not match:
                raise ValueError(f"Missing {field} in {chart}/Chart.yaml")
            check(match.group(1).strip("\"'"), snapshot[field], f"{chart.name} {field}")
        check(tree_id(chart / "templates"), snapshot["templatesTree"], f"{chart.name} templates")
        check(object_id("blob", (chart / "values.yaml").read_bytes()),
              snapshot["valuesBlob"], f"{chart.name} default values")
        print(f"PASS {chart.name}: exact upstream name, version, appVersion, templates and defaults")
    helper = manifest["helper"]
    check(tree_id(ROOT / "charts" / helper["directory"] / "templates"),
          helper["templatesTree"], "StakeWise common helper templates")
    print("PASS stakewise-common: exact upstream helper templates")


if __name__ == "__main__":
    main()
