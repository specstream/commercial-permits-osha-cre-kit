"""OSHA inspections with citations: establishment, industry, violations by kind, penalties and standards cited.

    python recipes/osha_violations.py
    python recipes/osha_violations.py --list /data/osha-violations/industry/construction/texas
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/osha-violations", ["Latest citation issued", "Establishment", "City", "State", "Industry", "Violations", "Serious", "Current penalty", "Source"])
