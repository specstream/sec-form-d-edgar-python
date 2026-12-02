"""Startups that filed an SEC Form D: amount raised, investors, industry, state and the filing.

    python recipes/form_d_startups.py
    python recipes/form_d_startups.py --list /data/funded-startups/raise/10m-plus/california
    python recipes/form_d_startups.py --rows --since 2026-11-01 --max-cents 500 --csv form_d.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/funded-startups", ["Filed", "Company", "Amount raised", "Industry", "Investors", "City", "State", "Source"])
