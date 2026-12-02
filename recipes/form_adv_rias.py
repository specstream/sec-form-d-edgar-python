"""SEC registered investment advisers from Form ADV, ranked by regulatory assets under management.

    python recipes/form_adv_rias.py
    python recipes/form_adv_rias.py --list /data/ria-by-aum/1b-plus/new-york
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/ria-by-aum", ["Rank", "Adviser", "City", "State", "Regulatory AUM", "Accounts", "Employees", "Website", "Source"])
