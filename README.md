\# ReadScore: A Readability Scorer for Children's, News and Academic Texts

&nbsp;

\*\*Course:\*\* CS1763 – Natural Language Processing, Al-Baha University (Dr. Mohammed Alliheedi)&nbsp;&nbsp;

\*\*Topic ID:\*\* A20

&nbsp;

\#\# Team Members & Contributions

\- \*\*Abdulaziz Ahmed Mohammed Alghamdi (445037670):\*\* Collected and cleaned the children's stories from Project Gutenberg (\`scripts/collect\_abdulaziz\_children.py\`).

\- \*\*Abdullah Faisal Saeed (445022921):\*\* Collected and cleaned the news articles from the NLTK Reuters corpus (\`scripts/collect\_abdullah\_news.py\`).

\- \*\*Nayef Ahmed Mohammed Shibber (445041807):\*\* Collected the academic abstracts via the arXiv API (\`scripts/academic\_texts.py\`) and prepared the academic data section.

\- \*\*Nomay Saeed Ahmed Al-Ghamdi (445002528):\*\* Implemented the ReadScore pipeline, custom rule-based syllable counter, CMUdict comparison, Flesch Reading Ease scorer, pairwise evaluation, box plot, and error analysis (\`ReadScore.ipynb\`).

\- \*\*Abdulmajeed Abdulkhaliq Ali Alzahrani (445005338):\*\* Authored the final project report and prepared the presentation slides.

&nbsp;

\#\# How to Run

&nbsp;

\#\#\# Option A: Google Colab (via Google Drive)

1\. Download/extract the \`ReadScore\` folder (containing \`ReadScore.ipynb\` and \`scripts/\`) and upload it to the root of your own Google Drive (\`MyDrive/ReadScore\`).

2\. Open \`ReadScore.ipynb\` in Google Colab and click \*\*Runtime \> Run all\*\*.

3\. Authorize access to your Google Drive when prompted. All tables and charts will be generated in \`results/\`.

&nbsp;

\#\#\# Option B: Local Jupyter / VS Code (No Google Drive needed)

1\. Install dependencies:

&nbsp;&nbsp;&nbsp;\`pip install nltk pandas matplotlib requests\`

2\. Open \`ReadScore.ipynb\` from inside the extracted \`ReadScore/\` folder and click \*\*Run All\*\*.

&nbsp;

&nbsp;

\#\# Generated Outputs (\`results/\`)

\- \`text\_scores.csv\`: Full metrics, ratios, CMUdict coverage, Flesch scores, and difficulty labels for all 15 texts.

\- \`mean\_scores.csv\`: Mean Baseline and Flesch scores per text category.

\- \`pairwise\_accuracy.csv\`: Share of text pairs ranked in the expected order (out of 75 pairs).

\- \`sample\_3\_texts.csv\`: Three example texts (one per category) with their scores.

\- \`errors\_analysis.csv\`: Ranking errors (Baseline) and syllable counting discrepancies (Rule-Based vs. CMUdict) sorted by type.

\- \`dataset\_sources\_15.csv\`: Consolidated dataset metadata for all 15 texts.

\- \`scores\_boxplot.png\`: Side-by-side box plot of Flesch Reading Ease scores (Rule-Based vs. CMUdict).

&nbsp;

\#\# Dataset Sources, Terms of Use, and Download Dates

&nbsp;

\| File \| Category \| Title \| Source \| Terms of Use \| Download Date \|

\| \--- \| \--- \| \--- \| \--- \| \--- \| \--- \|

\| \`story\_11.txt\` \| children \| Alice's Adventures in Wonderland \| https\://www\.gutenberg.org/ebooks/11 \| Public Domain (US / Project Gutenberg) \| 2026-12-09 \|

\| \`story\_16.txt\` \| children \| Peter Pan (Peter and Wendy) \| https\://www\.gutenberg.org/ebooks/16 \| Public Domain (US / Project Gutenberg) \| 2026-12-09 \|

\| \`story\_55.txt\` \| children \| The Wonderful Wizard of Oz \| https\://www\.gutenberg.org/ebooks/55 \| Public Domain (US / Project Gutenberg) \| 2026-12-09 \|

\| \`story\_236.txt\` \| children \| The Jungle Book \| https\://www\.gutenberg.org/ebooks/236 \| Public Domain (US / Project Gutenberg) \| 2026-12-09 \|

\| \`story\_113.txt\` \| children \| The Secret Garden \| https\://www\.gutenberg.org/ebooks/113 \| Public Domain (US / Project Gutenberg) \| 2026-12-09 \|

\| \`news\_1\_earn\_test\_15063.txt\` \| news \| Reuters story \- earn (\`test/15063\`) \| NLTK Reuters (\`test/15063\`) \- https\://www\.nltk.org/book/ch02.html \| Reuters Ltd. copyright; research-use corpus. Do not publicly redistribute raw article text. \| 2026-12-09 \|

\| \`news\_2\_acq\_training\_11504.txt\` \| news \| Reuters story \- acq (\`training/11504\`) \| NLTK Reuters (\`training/11504\`) \- https\://www\.nltk.org/book/ch02.html \| Reuters Ltd. copyright; research-use corpus. Do not publicly redistribute raw article text. \| 2026-12-09 \|

\| \`news\_3\_crude\_training\_10080.txt\` \| news \| Reuters story \- crude (\`training/10080\`) \| NLTK Reuters (\`training/10080\`) \- https\://www\.nltk.org/book/ch02.html \| Reuters Ltd. copyright; research-use corpus. Do not publicly redistribute raw article text. \| 2026-12-09 \|

\| \`news\_4\_grain\_test\_15875.txt\` \| news \| Reuters story \- grain (\`test/15875\`) \| NLTK Reuters (\`test/15875\`) \- https\://www\.nltk.org/book/ch02.html \| Reuters Ltd. copyright; research-use corpus. Do not publicly redistribute raw article text. \| 2026-12-09 \|

\| \`news\_5\_trade\_training\_7135.txt\` \| news \| Reuters story \- trade (\`training/7135\`) \| NLTK Reuters (\`training/7135\`) \- https\://www\.nltk.org/book/ch02.html \| Reuters Ltd. copyright; research-use corpus. Do not publicly redistribute raw article text. \| 2026-12-09 \|

\| \`academic\_text\_1.txt\` \| academic \| BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding \| https\://arxiv.org/abs/1810.04805 \| arXiv non-exclusive license (educational/non-commercial use) \| 2026-12-09 17:30 UTC \|

\| \`academic\_text\_2.txt\` \| academic \| Attention Is All You Need \| https\://arxiv.org/abs/1706.03762 \| arXiv non-exclusive license (educational/non-commercial use) \| 2026-12-09 17:30 UTC \|

\| \`academic\_text\_3.txt\` \| academic \| RoBERTa: A Robustly Optimized BERT Pretraining Approach \| https\://arxiv.org/abs/1907.11692 \| arXiv non-exclusive license (educational/non-commercial use) \| 2026-12-09 17:30 UTC \|

\| \`academic\_text\_4.txt\` \| academic \| Language Models are Few-Shot Learners \| https\://arxiv.org/abs/2005.14165 \| arXiv non-exclusive license (educational/non-commercial use) \| 2026-12-09 17:30 UTC \|

\| \`academic\_text\_5.txt\` \| academic \| Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer \| https\://arxiv.org/abs/1910.10683 \| CC BY 4.0 (arXiv open access) \| 2026-12-09 17:30 UTC \|

&nbsp;

&nbsp;