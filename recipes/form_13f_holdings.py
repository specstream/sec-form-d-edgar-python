"""Institutional managers that filed Form 13F: reported value, positions and largest holding.

    python recipes/form_13f_holdings.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/institutional-holdings", ["Manager", "City", "State or country", "Reported value", "Positions", "Largest holding", "Filed", "Source"])
