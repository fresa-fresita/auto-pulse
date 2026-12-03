# Sources and what is verified

The site shows headline, source name, date and link only. It does not copy article text.

| Panel | Source | Status |
|---|---|---|
| Headlines | RSS feeds from CBT News, Automotive World, Auto Rental News and Electrek | Feed addresses are best guesses and were not checked before launch. A feed that fails is skipped and shown as unavailable under Sources on the page. Check each outlet's terms for headline display |
| Recalls | NHTSA recall flat file, `static.nhtsa.gov/odi/ffdd/rcl/FLAT_RCL_POST_2010.zip`. NHTSA data is public domain | The column positions in `scripts/fetch_recalls.py` come from NHTSA's data dictionary and were not tested against the live file. The script checks the layout on every run and keeps the previous data if it does not match |
| Markets | No price data. Each ticker links to its Yahoo Finance quote page | Prices were dropped because no free source clearly allowed public display |
| Rental and leasing | The same news feeds, filtered by keyword, plus Hertz and Avis Budget prices | Keyword filtering is rough and can include off-topic items |

## Known limits

- Topic tags on headlines come from keywords in the title. They are a guide, not a classification.
- Lawsuit and deal headlines report what outlets published. They are claims and reports, not findings.
- Nothing has been tested against the live feeds from this repository yet. The first run of the daily workflow is the first real test. Check the Actions tab and the Sources list on the page after it runs.

## Flexcar news

- Google News search RSS for "Flexcar" feeds the Flexcar news section (`data/flexcar.json`, kept 60 days). Only items whose headline names Flexcar are kept.
- Both feed URLs are unverified until the first workflow run. Links go through Google News and open the publisher's article.

## Competitor watch

- One Google News search RSS per company: Turo, Zipcar, Hertz, Enterprise, Kyte, SIXT+ and Autonomy (`data/competitors.json`, kept 30 days, 12 per company). Only items whose headline names the company are kept. The queries are in `scripts/fetch_competitors.py`.
- Unverified until the first workflow run. A company with no recent headlines shows an empty-state message.

## Search trends

- Google Trends embed widgets (top related searches and interest over time, last 12 months) for the search word "auto" in a chosen US state. Loaded in the visitor's browser from Google only when the section scrolls into view. Nothing is stored in this repository.
- The loader address is in `assets/app.js` (`LOADER`). If Google changes it, the section shows a link to the same view on Google Trends instead.
- State outlines in `assets/us-map.js` come from US Atlas (US Census data, public domain).
- Unverified from this repository. Check the live page after it deploys.
