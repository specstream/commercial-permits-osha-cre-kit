"""US commercial building permits of $250,000 or more: value, work, use, address, contractor and the permit record.

    python recipes/commercial_permits.py
    python recipes/commercial_permits.py --list /data/commercial-permits/city/austin-tx/1m-plus
    python recipes/commercial_permits.py --rows --since 2026-11-01 --max-cents 500 --csv permits.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/commercial-permits", ["Issued", "Value", "Work", "Use", "Address", "City", "Contractor", "Source"])
