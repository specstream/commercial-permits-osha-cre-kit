# Commercial permits, OSHA citations and WARN notices for CRE, insurance and construction

A Python toolkit for commercial real estate, insurance, lending and construction teams, from datasets kept by [SpecStream](https://specstream.ai/?src=gh-cre-kit), the live web data engine: high value commercial building permits, OSHA citations with penalties, and WARN layoff and closure notices. Each row is read from the city, OSHA or state record and carries its URL.

| Dataset | Rows on December 2, 2026 | Page |
|---|---|---|
| US commercial building permits of $250K and up, issued since November 24, 2024: value, work, use, address, contractor | 49,107 | [/data/commercial-permits](https://specstream.ai/data/commercial-permits) |
| OSHA inspections with citations since November 2021: establishment, industry, serious, willful and repeat violations, penalties | 177,584 | [/data/osha-violations](https://specstream.ai/data/osha-violations) |
| WARN layoff and closure notices: employer, location, workers affected, effective date | 52,709 | [/data/layoffs](https://specstream.ai/data/layoffs) |

Each recipe prints the dataset's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/commercial-permits-osha-cre-kit
cd commercial-permits-osha-cre-kit

python recipes/commercial_permits.py      # no key, no install
python recipes/osha_violations.py
python recipes/warn_layoffs.py
```

Without a key, each prints the 10 newest rows. Narrow by city, state, value, industry, severity or year:

```bash
python find_lists.py "commercial permits austin"
#       400  $    20.00  /data/commercial-permits/city/austin-tx
#       332  $    16.60  /data/commercial-permits/city/austin-tx/1m-plus

python recipes/commercial_permits.py --list /data/commercial-permits/city/austin-tx/1m-plus
python recipes/osha_violations.py --list /data/osha-violations/industry/construction/texas
python recipes/warn_layoffs.py --list /data/layoffs/state/texas/100-plus-workers
```

## Triggers for one state

```bash
python triggers.py texas
# Commercial building permits in Texas: 2,798 rows, issued 2024-11-24 to 2026-11-18
# OSHA workplace violations in Texas: 7,118 rows, citations 2021-11-18 to 2026-10-13
# WARN layoff notices in Texas: 7,377 rows
```

With a key, each run takes the permits, citations and notices your key has not had and writes them to one CSV: new construction to underwrite or lease, sites with safety findings, and employers shrinking or closing a location.

```bash
export SPECSTREAM_API_KEY=your_key
python triggers.py texas --rows --max-cents 1500 --csv texas_triggers.csv
```

Run it weekly from cron. SpecStream also sends new permits to Slack, email, a sheet or your CRM: [specstream.ai/permits-monitor](https://specstream.ai/permits-monitor).

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/commercial-permits")                                   # rows, columns, period, last update
sample("/data/commercial-permits")                                     # the 10 newest rows, free
find_lists("commercial permits austin")                            # narrower lists, with row counts
rows("/data/commercial-permits", max_cents=0)                          # prices the rows waiting, charges nothing
rows("/data/commercial-permits", max_cents=500, since="2026-11-01")    # rows up to $5, the cursor followed for you
rows("/data/commercial-permits", max_cents=500, new_only=True)         # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. Run `rows(..., new_only=True)` from cron and you have a weekly feed.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |


## Links

* For commercial real estate: [specstream.ai/for/commercial-real-estate](https://specstream.ai/for/commercial-real-estate)
* Permits monitor: [specstream.ai/permits-monitor](https://specstream.ai/permits-monitor)
* OSHA violations: [specstream.ai/data/osha-violations](https://specstream.ai/data/osha-violations)
* WARN layoff notices: [specstream.ai/data/layoffs](https://specstream.ai/data/layoffs)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Free tools and open datasets

* Free tools: [Dataset finder](https://specstream.ai/tools/dataset-finder), [Global store locations finder](https://specstream.ai/tools/global-store-locations-finder), [Global manufacturer finder](https://specstream.ai/tools/global-manufacturer-finder)
* Open datasets with a DOI on Zenodo: [US WARN Act layoff notices 2025 to 2026](https://zenodo.org/records/24814065), [US retail and commercial chain store locations 2026](https://zenodo.org/records/24808908)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
