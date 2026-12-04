# SEC Form D, Form C, Form ADV and 13F in Python

Python recipes for four SEC filing datasets kept by [SpecStream](https://specstream.ai/?src=gh-sec-form-d), the live web data engine. Each row is read from the filing on SEC EDGAR or IAPD and carries the filing's URL.

| Dataset | Rows on December 2, 2026 | Page |
|---|---|---|
| Startups that filed a Form D in 2026: amount raised, investors, industry, state | 6,066 | [/data/funded-startups](https://specstream.ai/data/funded-startups) |
| Crowdfunding raises on Form C: portal, target, maximum, deadline, revenue | 9,225 | [/data/crowdfunding](https://specstream.ai/data/crowdfunding) |
| Registered investment advisers from Form ADV, ranked by regulatory AUM | 18,156 | [/data/ria-by-aum](https://specstream.ai/data/ria-by-aum) |
| Form 13F filers, quarter ended June 30, 2026: reported value, positions, largest holding | 8,717 | [/data/institutional-holdings](https://specstream.ai/data/institutional-holdings) |

Each recipe prints the dataset's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/sec-form-d-edgar-python
cd sec-form-d-edgar-python

python recipes/form_d_startups.py           # no key, no install
python recipes/form_c_crowdfunding.py
python recipes/form_adv_rias.py
python recipes/form_13f_holdings.py
```

Without a key, each prints the 10 newest rows. Narrow any dataset by state, size, industry or date:

```bash
python find_lists.py "funded startups california"
#     1,008  $    50.40  /data/funded-startups/state/california
#       467  $    23.35  /data/funded-startups/raise/5m-plus/california

python recipes/form_d_startups.py --list /data/funded-startups/raise/5m-plus/california
python recipes/form_adv_rias.py --list /data/ria-by-aum/1b-plus/new-york
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/form_d_startups.py --rows --since 2026-11-01 --max-cents 0      # prices them, charges nothing
python recipes/form_d_startups.py --rows --since 2026-11-01 --max-cents 500 --csv form_d.csv
```

## A weekly Form D feed

```bash
# cron: every Monday at 8
0 8 * * 1  cd /path/to/sec-form-d-edgar-python && SPECSTREAM_API_KEY=... python recipes/weekly_form_d_feed.py --min-raise 5000000 --max-cents 1000
```

Each run takes only the filings your key has not had and writes the ones that raised $5M or more to a dated CSV. SpecStream also delivers the same feed to Slack, email, a sheet or a webhook: [specstream.ai/sec-form-d-feed](https://specstream.ai/sec-form-d-feed).

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/funded-startups")                                   # rows, columns, period, last update
sample("/data/funded-startups")                                     # the 10 newest rows, free
find_lists("funded startups california 10m")                            # narrower lists, with row counts
rows("/data/funded-startups", max_cents=0)                          # prices the rows waiting, charges nothing
rows("/data/funded-startups", max_cents=500, since="2026-11-01")    # rows up to $5, the cursor followed for you
rows("/data/funded-startups", max_cents=500, new_only=True)         # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. Run `rows(..., new_only=True)` from cron and you have a weekly feed.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit when you sign up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |


## Links

* Form D feed: [specstream.ai/sec-form-d-feed](https://specstream.ai/sec-form-d-feed)
* Every list: [specstream.ai/data](https://specstream.ai/data)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Related data and plans

* Investors and private funds: [VC and PE investor data](https://specstream.ai/vc-pe-investor-data) and the free [VC investor finder](https://specstream.ai/tools/vc-investor-finder)
* Open samples with DOIs: [private fund managers from SEC Form ADV](https://zenodo.org/records/24814044) and [SEC Form C crowdfunding companies](https://zenodo.org/records/24814059)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Live web search and page text inside Clay tables: [specstream.ai/integrations/clay](https://specstream.ai/integrations/clay)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
