"""ReadScore - Abdulaziz Alghamdi's children's-story data collector.

Downloads eight public-domain children's/juvenile books from Project Gutenberg,
removes the Gutenberg distribution header/footer, and records word/sentence counts.

Google Colab:
    !pip -q install nltk requests
    %run collect_abdulaziz_children.py

Output folder: ReadScore_Abdulaziz_Children_Output/
"""
from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Dict, List

import nltk
import requests
from nltk.tokenize import sent_tokenize

OUTPUT_DIR = Path("ReadScore_Abdulaziz_Children_Output")
DATA_DIR = OUTPUT_DIR / "texts"

STORIES = [
    {
        "title": "Alice's Adventures in Wonderland",
        "author": "Lewis Carroll",
        "author_death_year": 1898,
        "gutenberg_id": 11,
        "source_url": "https://www.gutenberg.org/ebooks/11",
        "text_url": "https://www.gutenberg.org/cache/epub/11/pg11.txt",
    },
    {
        "title": "Peter Pan (Peter and Wendy)",
        "author": "J. M. Barrie",
        "author_death_year": 1937,
        "gutenberg_id": 16,
        "source_url": "https://www.gutenberg.org/ebooks/16",
        "text_url": "https://www.gutenberg.org/cache/epub/16/pg16.txt",
    },
    {
        "title": "The Wonderful Wizard of Oz",
        "author": "L. Frank Baum",
        "author_death_year": 1919,
        "gutenberg_id": 55,
        "source_url": "https://www.gutenberg.org/ebooks/55",
        "text_url": "https://www.gutenberg.org/cache/epub/55/pg55.txt",
    },
    {
        "title": "The Jungle Book",
        "author": "Rudyard Kipling",
        "author_death_year": 1936,
        "gutenberg_id": 236,
        "source_url": "https://www.gutenberg.org/ebooks/236",
        "text_url": "https://www.gutenberg.org/cache/epub/236/pg236.txt",
    },
    {
        "title": "The Secret Garden",
        "author": "Frances Hodgson Burnett",
        "author_death_year": 1924,
        "gutenberg_id": 113,
        "source_url": "https://www.gutenberg.org/ebooks/113",
        "text_url": "https://www.gutenberg.org/cache/epub/113/pg113.txt",
    },
    # Additional reserve texts, included to respond to the instructor's dataset-size note.
    {
        "title": "Black Beauty",
        "author": "Anna Sewell",
        "author_death_year": 1878,
        "gutenberg_id": 271,
        "source_url": "https://www.gutenberg.org/ebooks/271",
        "text_url": "https://www.gutenberg.org/cache/epub/271/pg271.txt",
    },
    {
        "title": "Anne of Green Gables",
        "author": "L. M. Montgomery",
        "author_death_year": 1942,
        "gutenberg_id": 45,
        "source_url": "https://www.gutenberg.org/ebooks/45",
        "text_url": "https://www.gutenberg.org/cache/epub/45/pg45.txt",
    },
    {
        "title": "The Adventures of Pinocchio",
        "author": "Carlo Collodi",
        "author_death_year": 1890,
        "gutenberg_id": 500,
        "source_url": "https://www.gutenberg.org/ebooks/500",
        "text_url": "https://www.gutenberg.org/cache/epub/500/pg500.txt",
    },
]


def download_nltk_tokenizer() -> None:
    """Install the sentence tokenizer data required by NLTK."""
    nltk.download("punkt_tab", quiet=True)
    nltk.download("punkt", quiet=True)


def clean_gutenberg(raw_text: str) -> str:
    """Keep the book body and remove Project Gutenberg's outer notices."""
    text = raw_text.lstrip("\ufeff")
    start = re.search(
        r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*",
        text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    end = re.search(
        r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*",
        text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if not start or not end or end.start() <= start.end():
        raise ValueError("Could not find the Project Gutenberg start/end markers. Check the downloaded edition.")
    body = text[start.end():end.start()]
    return re.sub(r"\n{3,}", "\n\n", body).strip()


def count_words(text: str) -> int:
    """Count word-like tokens, preserving contractions as one token."""
    return len(re.findall(r"\b[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)?\b", text))


def count_sentences(text: str) -> int:
    """Count sentences using the same NLTK English tokenizer for each story."""
    return len(sent_tokenize(text, language="english"))


def main() -> None:
    download_nltk_tokenizer()
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    rows: List[Dict[str, object]] = []
    headers = {"User-Agent": "ReadScore student NLP course project"}

    for story in STORIES:
        response = requests.get(story["text_url"], headers=headers, timeout=60)
        response.raise_for_status()
        response.encoding = "utf-8"
        body = clean_gutenberg(response.text)
        filename = f"story_{story['gutenberg_id']}.txt"
        (DATA_DIR / filename).write_text(body, encoding="utf-8")

        row = {
            "owner": "Abdulaziz Alghamdi",
            "text_type": "children_story",
            "title": story["title"],
            "author": story["author"],
            "author_death_year": story["author_death_year"],
            "gutenberg_id": story["gutenberg_id"],
            "file_name": filename,
            "word_count": count_words(body),
            "sentence_count": count_sentences(body),
            "source_url": story["source_url"],
            "text_download_url": story["text_url"],
            "collection_date": "2026-12-09",
        }
        rows.append(row)
        print(f"[{len(rows)}/{len(STORIES)}] {story['title']}: {row['sentence_count']} sentences, {row['word_count']} words")

    manifest_path = OUTPUT_DIR / "manifest_abdulaziz.csv"
    fields = list(rows[0].keys())
    with manifest_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nDone. Text files: {DATA_DIR.resolve()}")
    print(f"Manifest: {manifest_path.resolve()}")
    print("Sentence totals are calculated from the downloaded cleaned texts, not estimated.")
    print("The first five stories match the original proposal; the remaining three are additional reserve texts.")


if __name__ == "__main__":
    main()
