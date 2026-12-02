"""Property and risk triggers for one state: new commercial permits, OSHA citations and WARN notices.

    python triggers.py texas                     how many of each the state holds, and the newest, free
    python triggers.py texas --rows --max-cents 1500 --csv texas_triggers.csv

With --rows, each run takes the rows of the three lists your key has not had (up to --max-cents across them)
and writes one CSV: a weekly lead list for brokers, insurers, lenders and contractors.
"""

import argparse

from specstream_lists import SpecStreamError, describe, find_lists, rows, sample, show, write_csv

FAMILIES = {
    "commercial-permits": ("Permit", "/data/commercial-permits/state/", ["Issued", "Value", "Use", "Address", "City", "Contractor"]),
    "osha-violations": ("OSHA citation", "/data/osha-violations/state/", ["Latest citation issued", "Establishment", "City", "Serious", "Current penalty"]),
    "warn": ("WARN notice", "/data/layoffs/state/", ["Notice date", "Employer", "City or location", "Workers affected", "Layoff or closure"]),
}

parser = argparse.ArgumentParser()
parser.add_argument("state", help="a US state name, such as texas or new-york")
parser.add_argument("--rows", action="store_true")
parser.add_argument("--max-cents", type=int, default=1500)
parser.add_argument("--csv", default="")
args = parser.parse_args()

state = args.state.lower().replace(" ", "-")
found_rows, budget = [], args.max_cents
for family, (label, prefix, columns) in FAMILIES.items():
    pages = [f["page"] for f in find_lists(state.replace("-", " "), family=family, limit=20) if f["page"] == prefix + state]
    if not pages:
        print(f"\n{label}s: no list for {state}")
        continue
    info = describe(pages[0])
    print(f"\n{info['title']}: {info['rows']:,} rows, {info.get('period', '')}\nhttps://specstream.ai{pages[0]}")
    if not args.rows:
        show(sample(pages[0])[:5], columns)
        continue
    try:
        new = rows(pages[0], max(budget // 3, 5), new_only=True)
    except SpecStreamError as error:
        raise SystemExit(str(error)) from None
    budget -= 5 * len(new)
    print(f"{len(new):,} new")
    show(new[:10], columns)
    found_rows += [{"Trigger": label, **r} for r in new]

if args.csv and found_rows:
    print("\nWrote", write_csv(found_rows, args.csv))
