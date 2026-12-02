"""WARN layoff and closure notices: employer, location, workers affected, notice and effective dates.

    python recipes/warn_layoffs.py
    python recipes/warn_layoffs.py --list /data/layoffs/state/texas/100-plus-workers
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/layoffs", ["Notice date", "Employer", "City or location", "State", "Workers affected", "Layoff or closure", "Effective date", "Source"])
