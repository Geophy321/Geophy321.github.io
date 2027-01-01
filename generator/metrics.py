"""Citation numbers from OpenAlex, kept in content/metrics.json.

    python generator/metrics.py          # fetch the newest numbers (GitHub runs this every Monday)
    python generator/metrics.py --test   # self-check
"""
import datetime
import json
import sys
import urllib.request
from pathlib import Path

AUTHOR = "A5057792760"
ORCID = "https://orcid.org/0000-0002-4155-6764"
FILE = Path(__file__).resolve().parent.parent / "content/metrics.json"


def parse(author):
    """The two numbers, or an error: a wrong or empty answer must never replace the last good numbers."""
    if author.get("orcid") != ORCID:
        raise ValueError(f"wrong author: {author.get('orcid')}")
    n = {"citations": author["cited_by_count"], "h_index": author["summary_stats"]["h_index"]}
    if not all(type(v) is int and v > 0 for v in n.values()):
        raise ValueError(f"unusable numbers: {n}")
    return n


def load():
    return json.loads(FILE.read_text())


def update():
    url = f"https://api.openalex.org/authors/{AUTHOR}?select=orcid,cited_by_count,summary_stats"
    with urllib.request.urlopen(url, timeout=60) as r:
        new = parse(json.load(r))
    if new != {k: load()[k] for k in new}:
        FILE.write_text(json.dumps({**new, "updated": datetime.date.today().isoformat()}) + "\n")
    print(new)


def test():
    good = {"orcid": ORCID, "cited_by_count": 5, "summary_stats": {"h_index": 2}}
    assert parse(good) == {"citations": 5, "h_index": 2}
    for bad in ({**good, "orcid": None}, {**good, "cited_by_count": 0}, {**good, "summary_stats": {"h_index": None}}):
        try:
            parse(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    assert parse({"orcid": ORCID, "cited_by_count": load()["citations"], "summary_stats": load()})
    print("self-check passed")


if __name__ == "__main__":
    test() if "--test" in sys.argv else update()
