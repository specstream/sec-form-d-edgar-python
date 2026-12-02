"""A weekly feed: the Form D filings your key has not had yet, written to a dated CSV. Run it from cron.

    SPECSTREAM_API_KEY=... python recipes/weekly_form_d_feed.py --min-raise 5000000 --max-cents 1000

A row costs 5 cents the first time your key takes it, and --max-cents caps the run.
"""
import argparse
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import SpecStreamError, rows, write_csv  # noqa: E402

parser = argparse.ArgumentParser()
parser.add_argument("--list", default="/data/funded-startups")
parser.add_argument("--min-raise", type=float, default=0, help="keep filings that raised at least this many dollars")
parser.add_argument("--max-cents", type=int, default=1000)
args = parser.parse_args()

try:
    new = rows(args.list, args.max_cents, new_only=True)
except SpecStreamError as error:
    raise SystemExit(str(error)) from None
if isinstance(new, dict):
    raise SystemExit(f"{new.get('new_rows_waiting', 0):,} new filings waiting, ${new.get('price_cents_all', 0) / 100:,.2f}. Run with --max-cents above 0 to take them.")
kept = [r for r in new if float(r.get("Amount raised") or 0) >= args.min_raise]
print(f"{len(new):,} new filings, {len(kept):,} raised ${args.min_raise:,.0f} or more.")
if kept:
    print("Wrote", write_csv(kept, f"form_d_{datetime.date.today():%Y-%m-%d}.csv"))
