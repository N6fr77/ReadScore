## Academic Data Collection and Preparation

### Purpose and scope
ReadScore evaluates whether a reading-ease score ranks three text types in the expected order of difficulty (children's stories > news articles > academic texts). Following the project proposal, the academic group consists of five open-access academic texts taken from arXiv. This part of the work was carried out by Nayef Shibber.

### Source selection
arXiv was chosen because it is an open-access repository, gives a stable identifier and URL for every paper, and hosts research in computer science and natural language processing. Five widely cited papers in the Computation and Language category were selected so that all texts come from the same field and have comparable style, which reduces topic variation inside the group. The selected texts are listed in Table 1.

**Table 1. Selected academic texts**

| Label | Paper | Authors (first) | Year | arXiv ID |
|---|---|---|---|---|
| Academic Text 1 | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | Devlin et al. | 2018 | 1810.04805 |
| Academic Text 2 | Attention Is All You Need | Vaswani et al. | 2017 | 1706.03762 |
| Academic Text 3 | RoBERTa: A Robustly Optimized BERT Pretraining Approach | Liu et al. | 2019 | 1907.11692 |
| Academic Text 4 | Language Models are Few-Shot Learners | Brown et al. | 2020 | 2005.14165 |
| Academic Text 5 | Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer | Raffel et al. | 2019 | 1910.10683 |

### Text type and collection procedure
The proposal allows open-access abstracts or introductions. Abstracts were used because they are self-contained, have a clear boundary, and can be retrieved in a consistent form from the arXiv API. Each abstract was downloaded programmatically through the official arXiv API using a short Python script, on [DOWNLOAD DATE – copy from `data/download_log.csv`]. Automatic retrieval avoids manual copying errors and records the exact download date. The README lists the source, URL, terms of use, and download date of every text, as required by the proposal.

### Preparation
The only processing applied was whitespace normalisation (line breaks replaced by single spaces). No words, numbers, or punctuation were changed, and no text was removed, so that the readability formula is applied to the original wording. The five texts were fixed before any scoring was run and are used once for the final results, in line with the evaluation design (no model is trained, so there is no train/test split). Each text is stored as a plain-text file and in one JSON file with its metadata, which can be loaded in Python with a single function and processed with NLTK sentence and word tokenizers and the CMU Pronouncing Dictionary.

### Role of the academic texts in the evaluation
Flesch Reading Ease is computed as 206.835 − 1.015 × (words / sentences) − 84.6 × (syllables / words), where higher scores mean easier text. For each text we compute the score with both syllable counters (our rule-based counter and CMUdict), together with the baseline (average sentence length). The academic texts form the third group in the comparison. If the formula behaves as expected, the mean score of the academic group should be lower than that of the news group, which in turn should be lower than that of the children's stories. The share of text pairs ranked in the expected order across the three groups is then reported for the formula and the baseline, and the academic texts also feed the error table (for example, abstracts with many technical terms or numbers may cause wrong syllable counts or unusual sentence splits).

### Limitations
Abstracts are short, so individual scores are less stable than for full articles. All five texts come from NLP and deep learning, so conclusions apply to this domain. Licences differ between papers; the texts are used only for non-commercial educational analysis and are credited to their authors.
