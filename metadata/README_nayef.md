# Academic Texts for ReadScore

**Course:** CS1763 – Natural Language Processing, Al-Baha University (Dr. Mohammed Alliheedi)
**Project:** ReadScore: A Readability Scorer for Children's, News and Academic Texts
**Responsible member:** Nayef Ahmed Mohammed Shibber (ID 445041807) – collection of the 5 academic texts

## 1. Contents

| File | Purpose |
|---|---|
| `academic_texts.py` | Downloads the five abstracts from the official arXiv API, builds the data files, and provides `load_academic_texts()` |
| `academic_sources.csv` | Verified bibliographic metadata of the five sources |
| `data/academic_texts.json` | *(created by the script)* the five texts + metadata + download timestamp |
| `data/texts/academic_text_1.txt … 5.txt` | *(created by the script)* one plain-text file per text, original wording only |
| `data/download_log.csv` | *(created by the script)* source, URL, exact download date/time, and word count of each text |

## 2. The five texts

All five are abstracts of arXiv papers in Computation and Language (NLP). Each record was checked on its arXiv abstract page.

| Label | Title | First author | Year | arXiv ID | URL |
|---|---|---|---|---|---|
| Academic Text 1 | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | Devlin | 2018 | 1810.04805 | https://arxiv.org/abs/1810.04805 |
| Academic Text 2 | Attention Is All You Need | Vaswani | 2017 | 1706.03762 | https://arxiv.org/abs/1706.03762 |
| Academic Text 3 | RoBERTa: A Robustly Optimized BERT Pretraining Approach | Liu | 2019 | 1907.11692 | https://arxiv.org/abs/1907.11692 |
| Academic Text 4 | Language Models are Few-Shot Learners | Brown | 2020 | 2005.14165 | https://arxiv.org/abs/2005.14165 |
| Academic Text 5 | Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer | Raffel | 2019 | 1910.10683 | https://arxiv.org/abs/1910.10683 |

**Download date of each text:** recorded automatically in `data/download_log.csv` (column `retrieved_at`) when you run the script. Copy those dates into the table above before submission.

## 3. How to use

```bash
pip install nltk pandas matplotlib
python academic_texts.py          # step 1: download (needs internet)
python academic_texts.py check    # step 2: optional word/sentence counts with NLTK
```

```python
from academic_texts import load_academic_texts

for t in load_academic_texts():
    print(t["label"], t["title"], len(t["text"].split()))
    # t["text"] is the original abstract, ready for nltk.sent_tokenize / word_tokenize / cmudict
```

Fields per record: `label, arxiv_id, title, authors, submitted, text_type, source, source_url, pdf_url, retrieved_at, text`.

## 4. Terms of use and attribution

- The texts are the authors' abstracts as served by arXiv. They are used here only for non-commercial, educational computation of readability statistics, and each is attributed to its authors with a link to its arXiv page.
- Licences differ per paper (for example, the arXiv non-exclusive licence applies to the BERT and Transformer pages; the T5 PDF carries a CC BY 4.0 notice). Check the "view license" link on each arXiv page and write the result in the project README, as the proposal requires terms of use for every text.
- The original wording is never edited. The script only normalises whitespace (line breaks → spaces).

## 5. Limitations (state these honestly in the report)

- Abstracts are short (typically 100–250 words), so Flesch scores per text are somewhat noisy.
- All five texts come from one sub-field (NLP/deep learning), so results describe this domain, not all academic writing.
- Abstracts contain technical terms and numbers that affect syllable counting.
