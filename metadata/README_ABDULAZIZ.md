# ReadScore — Abdulaziz Alghamdi
## Children's-story collection

This folder is only for Abdulaziz's assigned part. It does not download Reuters news or create Abdullah's files.

### Contents
- `collect_abdulaziz_children.py`: downloads and cleans the selected books, then counts words and sentences.
- `source_catalog_abdulaziz.csv`: titles, authors, Gutenberg IDs, and source links.

### Run in Google Colab
Upload `collect_abdulaziz_children.py`, then run:

```python
!pip -q install nltk requests
%run collect_abdulaziz_children.py
```

The script creates `ReadScore_Abdulaziz_Children_Output/` with eight `.txt` files and `manifest_abdulaziz.csv`. The exact sentence and word counts are calculated after download; they are not estimates.

### Selected texts
The first five are the original proposal set. The final three are reserve titles added in response to the instructor's note about using approximately 20–25 texts across the group.

1. Alice's Adventures in Wonderland — Lewis Carroll — [Project Gutenberg #11](https://www.gutenberg.org/ebooks/11)
2. Peter Pan (Peter and Wendy) — J. M. Barrie — [Project Gutenberg #16](https://www.gutenberg.org/ebooks/16)
3. The Wonderful Wizard of Oz — L. Frank Baum — [Project Gutenberg #55](https://www.gutenberg.org/ebooks/55)
4. The Jungle Book — Rudyard Kipling — [Project Gutenberg #236](https://www.gutenberg.org/ebooks/236)
5. The Secret Garden — Frances Hodgson Burnett — [Project Gutenberg #113](https://www.gutenberg.org/ebooks/113)
6. Black Beauty — Anna Sewell — [Project Gutenberg #271](https://www.gutenberg.org/ebooks/271)
7. Anne of Green Gables — L. M. Montgomery — [Project Gutenberg #45](https://www.gutenberg.org/ebooks/45)
8. The Adventures of Pinocchio — Carlo Collodi — [Project Gutenberg #500](https://www.gutenberg.org/ebooks/500)

### Use and attribution
Project Gutenberg labels these editions as public domain in the United States. Project Gutenberg advises users outside the U.S. to check local copyright law. The works' authors died more than 50 years ago; still retain title, author, and source attribution in the course project. Check the exact edition's terms on its Gutenberg page.

### Important
The instructor mentioned that long texts with over 500 sentences may mean fewer documents are enough, while shorter texts may require more. This script reports each story's actual sentence count so the group can make that decision with evidence. Do not claim that every story exceeds 500 sentences unless the generated manifest confirms it.
