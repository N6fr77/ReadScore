# ReadScore — Abdullah Saeed
## News-article collection

This folder is only for Abdullah's assigned part. It does not download children's books or create Abdulaziz's files.

### Contents
- `collect_abdullah_news.py`: downloads the NLTK Reuters corpus, selects eight distinct news records, cleans their text, and counts words and sentences.
- `source_catalog_abdullah.csv`: topic categories, corpus details, and source link.

### Run in Google Colab
Upload `collect_abdullah_news.py`, then run:

```python
!pip -q install nltk
%run collect_abdullah_news.py
```

The script creates `ReadScore_Abdullah_News_Output/` with eight local `.txt` files and `manifest_abdullah.csv`. It prints the selected Reuters file ID and actual sentence/word counts for every article.

### Selection plan
The first five categories represent the original five article records; the last three are reserve records added after the instructor's note about the overall dataset size.

1. `earn` — company earnings
2. `acq` — acquisitions
3. `crude` — crude oil
4. `grain` — grains and agriculture
5. `trade` — international trade
6. `coffee` — coffee market
7. `cocoa` — cocoa market
8. `copper` — copper market

For reproducibility, the script chooses the longest unused Reuters document in each category based on NLTK sentence segmentation. It writes the exact Reuters document ID to the generated manifest. Final sentence counts are then calculated from the cleaned article using NLTK's English sentence tokenizer.

### Source
- NLTK Book, Chapter 2, accessing text corpora: https://www.nltk.org/book/ch02.html
- NLTK Reuters corpus: Reuters-21578 ApteMod distribution.

### Copyright / sharing restriction
Reuters news text is copyrighted by Reuters Ltd. The Reuters corpus distributed with NLTK is provided for research use. Keep the raw Reuters `.txt` files for the course project and do not publish or redistribute them in a public GitHub repository or public ZIP unless the rights holder or instructor confirms a permitted method. The script, source citation, selected Reuters file IDs, and counts can be documented separately.

### Instructor's dataset-size note
The generated manifest contains the actual sentence count for each article. Newswire articles can be much shorter than full-length books, so compare the reported counts with the instructor's guidance before deciding whether more news documents are needed. Do not report unverified sentence totals.
