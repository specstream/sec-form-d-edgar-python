"""Crowdfunding raises filed with the SEC on Form C: target, maximum, deadline, funding portal and financials.

    python recipes/form_c_crowdfunding.py
    python recipes/form_c_crowdfunding.py --rows --new-only --max-cents 300
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/crowdfunding", ["Filed", "Company", "State", "Funding portal", "Security", "Target", "Maximum", "Deadline", "Source"])
