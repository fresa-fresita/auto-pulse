"""Collect recent news for each competitor, for the Competitor watch section. Headline, link, publisher and date only."""
from urllib.parse import quote_plus

from common import fetch, now_iso, read_json, write_json
from fetch_news import merge, parse_feed

# id, label, Google News search, regex the headline must match (keeps unrelated stories out)
COMPANIES = [
    ("turo", "Turo", "Turo car sharing", r"\bturo\b"),
    ("zipcar", "Zipcar", "Zipcar", r"\bzipcar\b"),
    ("hertz", "Hertz", "Hertz car rental", r"\bhertz\b"),
    ("enterprise", "Enterprise", "Enterprise Rent-A-Car OR \"Enterprise Mobility\"", r"enterprise (rent|mobility|holdings)"),
    ("kyte", "Kyte", "Kyte car rental delivery", r"\bkyte\b"),
    ("sixt", "SIXT+", "SIXT+ car subscription OR Sixt car rental", r"\bsixt\b"),
    ("autonomy", "Autonomy", "Autonomy car subscription", r"\bautonomy\b"),
]
KEEP_DAYS = 30
MAX_ITEMS = 12


def url(query):
    return "https://news.google.com/rss/search?q=" + quote_plus(query) + "&hl=en-US&gl=US&ceid=US:en"


def main():
    old = {c["id"]: c for c in read_json("competitors.json", {"companies": []}).get("companies", [])}
    out, ok = [], 0
    for cid, label, query, pattern in COMPANIES:
        prev = old.get(cid, {}).get("items", [])
        try:
            fresh = parse_feed(fetch(url(query)), "Google News", item_source=True, must_match=pattern)
            ok += 1
        except Exception as exc:  # noqa: BLE001
            print("competitors: %s feed failed, keeping previous data (%s)" % (label, str(exc)[:120]))
            fresh = []
        out.append({"id": cid, "name": label, "items": merge(prev, fresh, KEEP_DAYS, MAX_ITEMS)})
    if not ok:
        return False
    write_json("competitors.json", {"updated": now_iso(), "companies": out})
    print("competitors: %d of %d feeds read" % (ok, len(COMPANIES)))
    return True


if __name__ == "__main__":
    main()
