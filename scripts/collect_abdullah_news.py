"""ReadScore - Abdullah Saeed's news-article data collector.

Selects eight distinct Reuters-21578 stories from the NLTK Reuters corpus,
using one topic per article. The selected local text files and exact counts
are saved for course-project analysis.

Google Colab:
    !pip -q install nltk
    %run collect_abdullah_news.py

Output folder: ReadScore_Abdullah_News_Output/

Rights reminder: Reuters article text is copyrighted and the NLTK corpus is
provided for research use. Do not publish or redistribute raw Reuters .txt
files in a public GitHub repository or public ZIP without permission.
"""
from __future__ import annotations

import csv
import html
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import nltk
from nltk.corpus import reuters
from nltk.tokenize import sent_tokenize

OUTPUT_DIR = Path("ReadScore_Abdullah_News_Output")
DATA_DIR = OUTPUT_DIR / "texts"

# The first five categories are the original five records in this assignment.
# Three extra categories are reserve records added after the instructor's note.
NEWS_CATEGORIES = ["earn", "acq", "crude", "grain", "trade", "coffee", "cocoa", "copper"]


def download_nltk_data() -> None:
    """Download the Reuters corpus and sentence-tokenizer resources."""
    nltk.download("reuters", quiet=True)
    nltk.download("punkt_tab", quiet=True)
    nltk.download("punkt", quiet=True)


def clean_reuters(raw_text: str) -> str:
    """Remove Reuters SGML tags and normalize whitespace."""
    text = re.sub(r"<[^>]+>", " ", raw_text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def count_words(text: str) -> int:
    """Count word-like tokens, preserving contractions as one token."""
    return len(re.findall(r"\b[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)?\b", text))


def count_sentences(text: str) -> int:
    """Count sentences using NLTK's English sentence tokenizer."""
    return len(sent_tokenize(text, language="english"))


def choose_longest_unused_article(category: str, used_ids: set[str]) -> Optional[Tuple[str, str, int, int]]:
    """Return the longest available article in a category, avoiding duplicate IDs.

    Length is ranked by NLTK's sentence segmentation, then the selected raw
    text is cleaned and its final sentence/word counts are calculated again.
    """
    candidates = list(reuters.fileids(category))
    candidates.sort(key=lambda file_id: (-len(reuters.sents(file_id)), file_id))

    for file_id in candidates:
        if file_id in used_ids:
            continue
        body = clean_reuters(reuters.raw(file_id))
        sentence_count = count_sentences(body)
        word_count = count_words(body)
        if body and sentence_count > 0:
            return file_id, body, sentence_count, word_count
    return None


def main() -> None:
    download_nltk_data()
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    used_ids: set[str] = set()
    rows: List[Dict[str, object]] = []

    for index, category in enumerate(NEWS_CATEGORIES, start=1):
        selected = choose_longest_unused_article(category, used_ids)
        if selected is None:
            raise RuntimeError(f"Could not select a Reuters story for category '{category}'.")

        file_id, body, sentence_count, word_count = selected
        used_ids.add(file_id)
        safe_id = re.sub(r"[^A-Za-z0-9_-]+", "_", file_id)
        filename = f"news_{index}_{category}_{safe_id}.txt"
        (DATA_DIR / filename).write_text(body, encoding="utf-8")

        row = {
            "owner": "Abdullah Saeed",
            "text_type": "news_article",
            "title": f"Reuters story - {category}",
            "category": category,
            "reuters_file_id": file_id,
            "file_name": filename,
            "word_count": word_count,
            "sentence_count": sentence_count,
            "source_url": "https://www.nltk.org/book/ch02.html",
            "corpus": "NLTK Reuters corpus (Reuters-21578 ApteMod)",
            "collection_date": "2026-12-09",
            "rights_note": "Reuters Ltd. copyright; research-use corpus. Do not publicly redistribute raw article text.",
        }
        rows.append(row)
        print(f"[{index}/{len(NEWS_CATEGORIES)}] {file_id} ({category}): {sentence_count} sentences, {word_count} words")

    manifest_path = OUTPUT_DIR / "manifest_abdullah.csv"
    fields = list(rows[0].keys())
    with manifest_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nDone. Local article files: {DATA_DIR.resolve()}")
    print(f"Manifest: {manifest_path.resolve()}")
    print("Use the manifest's actual sentence/word counts in the project report.")
    print("Do not upload the raw Reuters text files to a public repository.")


if __name__ == "__main__":
    main()
