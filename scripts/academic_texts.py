"""
ReadScore (CS1763 - Natural Language Processing, Al-Baha University)
Academic text collection module  -  responsibility: Nayef Shibber (5 academic texts)

Usage
-----
    python academic_texts.py            # download the 5 abstracts from arXiv and build the data files
    python academic_texts.py check      # print word/sentence statistics (needs NLTK 'punkt')

In your analysis code:
    from academic_texts import load_academic_texts
    texts = load_academic_texts()       # list of dicts: label, title, text, source_url, retrieved_at, ...

The abstracts are NOT stored in this pack. They are downloaded directly from arXiv's
official API on your machine, so that the download date recorded in the log is the true
date and the text is exactly what arXiv serves (no manual copying errors).
Only the Python standard library is needed for downloading.
"""
import csv
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA_DIR = BASE / "data"
TEXT_DIR = DATA_DIR / "texts"
JSON_PATH = DATA_DIR / "academic_texts.json"
LOG_PATH = DATA_DIR / "download_log.csv"
API_URL = "https://export.arxiv.org/api/query?id_list={ids}&max_results=10"
ATOM = {"a": "http://www.w3.org/2005/Atom"}

# Source list: (label, arXiv identifier). Titles/authors are re-read from the API response.
SOURCES = [
    ("Academic Text 1", "1810.04805"),  # BERT
    ("Academic Text 2", "1706.03762"),  # Attention Is All You Need
    ("Academic Text 3", "1907.11692"),  # RoBERTa
    ("Academic Text 4", "2005.14165"),  # GPT-3 (Language Models are Few-Shot Learners)
    ("Academic Text 5", "1910.10683"),  # T5
]


def clean(text: str) -> str:
    """Normalise whitespace only (arXiv abstracts contain hard line breaks). Wording is untouched."""
    return re.sub(r"\s+", " ", text).strip()


def parse_feed(xml_bytes: bytes) -> dict:
    """Return {arxiv_id_without_version: record} from an arXiv Atom feed."""
    root = ET.fromstring(xml_bytes)
    records = {}
    for entry in root.findall("a:entry", ATOM):
        raw_id = entry.findtext("a:id", default="", namespaces=ATOM)  # http://arxiv.org/abs/1810.04805v2
        arxiv_id = re.sub(r"v\d+$", "", raw_id.rsplit("/abs/", 1)[-1])
        records[arxiv_id] = {
            "title": clean(entry.findtext("a:title", default="", namespaces=ATOM)),
            "authors": [clean(a.findtext("a:name", default="", namespaces=ATOM))
                        for a in entry.findall("a:author", ATOM)],
            "published": entry.findtext("a:published", default="", namespaces=ATOM)[:10],
            "text": clean(entry.findtext("a:summary", default="", namespaces=ATOM)),
        }
    return records


def fetch(opener=urllib.request.urlopen) -> list:
    ids = ",".join(i for _, i in SOURCES)
    with opener(API_URL.format(ids=ids), timeout=30) as resp:
        records = parse_feed(resp.read())
    retrieved_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    out = []
    for label, arxiv_id in SOURCES:
        rec = records.get(arxiv_id)
        if rec is None or not rec["text"]:
            raise RuntimeError(f"{arxiv_id} was not returned by the arXiv API; do not continue with missing data.")
        out.append({
            "label": label,
            "arxiv_id": arxiv_id,
            "title": rec["title"],
            "authors": rec["authors"],
            "submitted": rec["published"],
            "text_type": "abstract",
            "source": "arXiv",
            "source_url": f"https://arxiv.org/abs/{arxiv_id}",
            "pdf_url": f"https://arxiv.org/pdf/{arxiv_id}",
            "retrieved_at": retrieved_at,
            "text": rec["text"],
        })
    return out


def save(records: list) -> None:
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    JSON_PATH.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    for r in records:
        n = r["label"].split()[-1]
        (TEXT_DIR / f"academic_text_{n}.txt").write_text(r["text"] + "\n", encoding="utf-8")
    with LOG_PATH.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["label", "title", "authors", "arxiv_id", "source_url", "retrieved_at", "words"])
        for r in records:
            w.writerow([r["label"], r["title"], "; ".join(r["authors"]), r["arxiv_id"],
                        r["source_url"], r["retrieved_at"], len(r["text"].split())])


def load_academic_texts() -> list:
    """Load the 5 texts created by fetch()/save(). Raises a clear error if you have not run the download yet."""
    if not JSON_PATH.exists():
        raise FileNotFoundError("Run `python academic_texts.py` first to download the texts.")
    return json.loads(JSON_PATH.read_text(encoding="utf-8"))


def check() -> None:
    import nltk
    from nltk.tokenize import sent_tokenize, word_tokenize
    for pkg in ("punkt", "punkt_tab"):
        nltk.download(pkg, quiet=True)
    print(f"{'Label':16} {'Words':>6} {'Sentences':>10}")
    for r in load_academic_texts():
        words = [w for w in word_tokenize(r["text"]) if re.search(r"[A-Za-z]", w)]
        print(f"{r['label']:16} {len(words):>6} {len(sent_tokenize(r['text'])):>10}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        check()
    else:
        recs = fetch()
        save(recs)
        for r in recs:
            print(f"{r['label']}: {r['title']}  ({len(r['text'].split())} words)")
        print(f"\nSaved to {DATA_DIR}")
