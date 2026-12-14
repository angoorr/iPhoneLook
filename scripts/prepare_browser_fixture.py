"""Expose the saved GPU device in the disposable CPU-only browser test."""
from pathlib import Path
import sys


def seedvr2_schema_fixture(comfy):
    source = comfy/"custom_nodes/seedvr2_videoupscaler/src/optimization/memory_manager.py"
    body = source.read_text(encoding="utf-8")
    anchor = "    return result if result else []\n"
    if body.count(anchor) != 1:
        raise ValueError("SeedVR2 CPU schema fixture needs re-audit")
    # The browser compiles only; it never executes a SeedVR2 model.
    source.write_text(body.replace(anchor, '    return result if result else ["cuda:0"]\n', 1),
                      encoding="utf-8")


if __name__ == "__main__":
    seedvr2_schema_fixture(Path(sys.argv[1]))
