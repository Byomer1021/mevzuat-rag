<!--
Final rapor taslağı (teslim 17 Aralık). Bütün bölümler Claude tarafından taslak olarak yazıldı.
- Ömer Can okuyacak, kendi sesine çevirecek.
- Ek B (kim ne yaptı): Ahmet Eren'in satırı boş, ekip doldurur. Gerçekte yapılan iş yazılmalı.
- Ek C (AI araçları): dürüst taslak. Rubrik AI kullanımının beyanını istiyor, ekip onaylamalı.
- Biçim: IEEE PDF (geçen yıl hoca böyle istemiş). LaTeX karşılığı raporlar/ieee/final.tex, bu dosyayla
  birlikte güncel tutulmalı.
- Sayıların hepsi docs/olcumler.md ve docs/kararlar.md'de.
-->

# Article or Window? Chunking Turkish University Regulations for Retrieval

Team 15 (RAGTU), CSE 484/654 Natural Language Processing, Gebze Technical University

## Abstract

Question answering over university regulations has to cut documents into chunks before retrieval.
We ask whether cutting Turkish regulations at their numbered articles (MADDE) retrieves the answer
sentence more often than fixed-length windows of the same count. Two indexes over 114 Gebze Technical
University sources differ only in chunk boundaries: 923 article chunks against 922 windows of 721
characters. Every answerable test question carries the verbatim sentence that answers it. On 106
comparable questions, articles raise evidence Recall@5 from 0.274 to 0.377 with BM25 (+10.4 points,
95% CI [+3.3, +17.9]) and from 0.429 to 0.618 with multilingual-e5-base (+18.9, [+8.5, +28.8]). The
gain survives removing the document-title prefix. Much of it comes from windows cutting the answer
sentence in two. If a window gets credit for any part of that sentence, the BM25 gain disappears and
the dense gain halves.

## 1 Introduction

Students at Gebze Technical University (GTÜ) answer most of their administrative questions by reading
regulations. How many credits may I take? When can I freeze my registration? Can I sit the make-up
exam after failing for absence? The rules are public, but they are spread over more than a hundred
PDFs, directives and FAQ pages, and the answer to a short question is often one sentence inside one
article. A retrieval-augmented generation (RAG) system can find that sentence and show it with its
source. Before it can search, though, it has to cut the documents into chunks.

The default in most RAG pipelines is a fixed-length window. Regulations seem to offer something better.
Turkish regulations are divided into numbered articles (MADDE), and an article usually states one rule.
Cutting at article boundaries should keep a rule in one piece. Whether this helps retrieval is not
obvious. Articles range from one sentence to several pages, and long ones exceed the input limit of
common embedding models. In the closest measurement we know of, on 907 Turkish laws, whole articles
lost to fixed windows with a dense retriever (agirgol, 2026). Its queries, however, were
cross-references between laws, not questions a student would ask.

We therefore ask a narrow question. On hand-written student questions about GTÜ's regulations, does
cutting the text at article boundaries retrieve the sentence that answers the question more often than
fixed-length chunks of the same count? We answer it separately for a lexical retriever (BM25) and a
dense one (multilingual-e5-base). The answer is "no" for a retriever if the 95% paired-bootstrap
interval of the difference contains zero. Everything except the chunk boundaries is held fixed. The two
indexes have the same number of chunks, the same documents and the same document-title prefix.
Retrieval is scored on the verbatim answer sentence, so both conditions are measured on the same
characters. The comparison ran once, on a test set frozen in advance.

Our contributions are:

- A controlled comparison of article and window chunking on Turkish university regulations. Articles
  win with both retrievers, by 10.4 points of evidence Recall@5 with BM25 and 18.9 points with e5. This
  supports our first claim (C1) and refutes the second (C2), which expected no difference with BM25.
- An ablation showing that the gain survives removing the document title (claim C3 holds), and an
  analysis showing that much of the gain comes from windows cutting the answer sentence in two.
- A versioned knowledge base of 114 GTÜ sources and 201 hand-written questions (51 dev, 150 test).
  Every answerable question carries its verbatim evidence, and the labelling agreement is measured.

## 2 Related work

**Retrieval-augmented generation.** Lewis et al. (2020) introduced RAG, which conditions a generator on
passages found by a dense retriever. Our system follows this pattern, and our question concerns one
design choice inside it: where the passages begin and end. We use two standard retrievers without
changes. BM25 (Robertson and Zaragoza, 2009) is the lexical baseline. multilingual-e5-base (Wang et al.,
2024) is a dense model trained on a billion multilingual text pairs. Its 512-token input cuts 43 of our
914 articles, a handicap of article chunks that we report.

**Chunking.** Qu et al. (2025) compare semantic chunking, which uses an embedding model to split documents
into semantically coherent segments, with fixed-size chunking. They find that its cost is not justified by consistent
gains. Their boundaries are detected by a model. Ours are declared by the document, so they cost
nothing to find. Jimeno Yepes et al. (2024) chunk financial reports by structural element type and
report better RAG results without tuning a chunk size. We study a structural unit in another genre and
compare it with windows of the same number of chunks, so that structure is not confounded with chunk
size.

**Legal retrieval.** LegalBench-RAG (Pipitone and Houir Alami, 2024) evaluates the retrieval step of
legal RAG on minimal text snippets located in the source documents, rather than on document IDs or
large chunks. Our evidence labels apply the same idea to Turkish regulations and student questions.
Reuter et al. (2025) name a failure they call Document-Level Retrieval Mismatch, in which the retriever
takes text from the wrong document, and reduce it by adding a document summary to every chunk. They
vary the context attached to a chunk. We hold it fixed, with the document title on every chunk in both
conditions, and our ablation asks whether articles still win once the title is removed. They do.

The closest work is a public study of 907 Turkish laws with 5,010 queries derived from the laws'
cross-references (agirgol, 2026). It is a repository, not a paper. With e5-small, whole articles found
fewer gold passages than 400-token windows (570 against 669). Cutting at paragraphs and adding the
law's name gave the best result (694), and the name was the largest single effect. Our setting differs
in the queries, which are student questions, and in the documents, which are university regulations
rather than laws. The two studies agree that naming the document matters. They disagree on whole
articles. One possible reason is visible in our split analysis: a question that asks about a single
rule loses most when a window cuts that rule in half.

## 3 Data

### 3.1 Sources

The knowledge base holds 114 sources downloaded from GTÜ's public web sites in October 2026
(table 1). 109 of them are PDFs: regulations, directives, implementation principles, guides,
curricula and three FAQ documents. The other five are the academic calendar, the catalogue of
student forms and three collections of web pages (FAQ and unit pages, 201 items). Every file is listed
in `data/kaynaklar.csv` with its URL, download date and sha256.

| source type | count |
|---|---|
| directive (yönerge) | 48 |
| curriculum | 21 |
| implementation principles (esaslar) | 17 |
| guide | 14 |
| regulation (yönetmelik) | 4 |
| FAQ (PDF) | 3 |
| other legal text | 2 |
| academic calendar, form catalogue | 2 |
| web collections | 3 |
| **total** | **114** |

*Table 1. Sources in the knowledge base.*

The knowledge base was frozen on 7 November 2026 as version `b3c7d85cce08`, before most test questions
were written. At freezing we checked every source against the live site. 110 of the 111 checkable
sources were current. The only change was in the form catalogue (two unit forms revised and one form
for department-head elections added, none of them for students), so the frozen version was kept. The web collections were not crawled again.

Officially published regulations are free to reproduce under Law 5846, Article 31. For directives
and web pages no licence is stated. The public repository keeps the files as published, each with its
URL and sha256, and we remove any file on request.

### 3.2 Preprocessing

PDF text is read at line level with PyMuPDF. Every PDF in the knowledge base has a text layer, so no
OCR is needed. One downloaded curriculum had none and was left out. The
quality-form header and footer that GTÜ prints on each page (document number, revision, page) is
removed. This drops 4.2% of all characters. A scan for personal data found no traces.

A rule-based parser finds article headings. It recognises eleven heading formats seen in the
documents, such as `MADDE 8-`, `MADDE-7 –`, `Madde 3.`, `MADDE 12a:` and `EK MADDE 1 –`, and it keeps
the article title when there is one. 49 PDFs are article-structured. They hold 914 articles (901 regular,
8 provisional, 5 additional) and 9 introductory chunks. The other 60 PDFs have no articles and are cut
into paragraphs with a target of 395 characters, the median article length. Curriculum tables have no
blank lines, so long blocks are split at line ends. The calendar is cut into rows (150), the form
catalogue into student forms (141) and the web collections into items (1,914 chunks). In total the
knowledge base has 5,537 chunks.

Every chunk keeps its document, page range and character offsets in the cleaned document text. An
automatic check confirms that the chunks of each document cover its cleaned text without loss or
overlap, and that each page range is the narrowest one that contains the chunk. Articles are short
but uneven: median 395 characters, 90th percentile 1,580, maximum 9,289.

### 3.3 Questions

**Schema.** A question has a type (single article, multi-article or unanswerable), a reference answer,
the gold chunk(s) that answer it and, for each gold chunk, the sentence that carries the answer,
copied verbatim (the evidence). A validator rejects a question if an evidence sentence cannot be found
in its gold chunk (whitespace-insensitive) or if the number of gold chunks does not match the type.

**Writing.** Questions were written in the student's voice first (FAQ topics, forms, the calendar) and
looked up in the regulations afterwards (`docs/soru-yazma.md`). The rule exists because questions
written while reading an article reuse its words, which favours BM25 and may favour article chunks.
Team members wrote in a browser page that searches the chunks and checks evidence as it is selected.

**Splits.** Nothing is trained, so there is no training set (table 2). The dev set (51 questions) was
written by one team member in October and used for all development. The test set (150 questions) was
written by three team members between mid-October and 11 November. It was frozen on 11 November
(sha256 `b4bae07e3a80`) before any method run on it. No question appears in both sets.

| | dev | test |
|---|---|---|
| single article | 30 | 111 |
| multi-article | 13 | 20 |
| unanswerable | 8 | 19 |
| **total** | **51** | **150** |
| authors | 1 | 3 |
| compared (primary set) | 37 | 106 |

*Table 2. Question sets. The primary set holds the answerable questions whose gold chunks all lie in
the 49 article-structured PDFs.*

**Review before freezing.** Every incoming test question was checked against its evidence. Some
question topics came from a brainstorming list. 52 reference answers had been copied from that list
and were rewritten by a team member. 49 reference answers contradicted their evidence, added
information the article does not contain or were incomplete, and these were corrected. Ten questions
had their gold chunks, evidence sentence or type fixed. In one case two questions had swapped evidence, and one question marked
unanswerable turned out to be answered in a GTÜ FAQ. Two questions were removed: a duplicate and one
the regulation does not answer clearly.

**Agreement.** To measure label reliability, 40 test questions (20 from each of the two main authors,
stratified by type) are labelled again by the other author, who does not see the original labels. We
report Cohen's κ for answerability and type, and the share of questions where both labellers point to
the same article, the same document and the same evidence sentence. The protocol was fixed before the
second labels were collected (decision K-026).

The two labels agree on answerability for 37 of the 40 questions (Cohen's κ 0.76, 95% CI [0.44,
1.00]). Agreement on type is lower (κ 0.49, [0.20, 0.74]), mostly because one labeller adds a second
supporting article where the other uses one. Of the 31 questions both call answerable, 27 (87%) share
at least one gold chunk, and where they do, the same evidence sentence was chosen in 24 of 27 cases.
All three answerability disagreements have their answer in a less obvious source, such as a
department FAQ or the faculty's exam rules, which the second labeller did not find. A few
disagreements are alternative valid sources. The same five-working-day bicycle rule appears in two
articles of one directive, and an internship question is answered both by the department's rules and
by the faculty's. Our metric credits only the gold chunk, so for such questions it can count a
correct retrieval as a miss. The reported recall is in this sense a lower bound.

**Example (dev).** "Derslere devam zorunluluğu yüzde kaç?" (What attendance rate do I need?) Gold
chunk: undergraduate regulation, Article 23, page 5. Evidence: "Teorik derslerde en az %70, laboratuvar
ve uygulamalı derslerde en az %80 devam zorunluluğu aranır."

## 4 Method

### 4.1 The two conditions

The comparison changes one thing: where chunks begin and end in the 49 article-structured PDFs.

- **Article chunks (method).** One chunk per article, with its heading: 923 chunks.
- **Windows (baseline).** The same 49 documents cut into windows of 721 characters, without overlap,
  each cut moved to the nearest word boundary: 922 chunks.

We chose 721 characters so that the two conditions have the same number of chunks, and therefore the
same mean chunk length. Dividing total characters by the article count gives 694. Word-boundary cuts
shorten windows, so we raised the size until the counts matched. The boundaries really differ: 60.1%
of articles are split across two or more windows, and 61.8% of windows touch more than one article.

Everything else is identical in the two conditions. The other 60 PDFs contribute the same paragraph
chunks, every chunk is indexed with its document title in front, and queries, retrievers and scoring
are the same. The experiment index holds only PDFs: 3,332 chunks with articles, 3,331 with windows.
Web pages, calendar rows and forms are left out of the experiment because they are identical in both
conditions. They cannot change the comparison, but FAQ pages written in the student's own words often
outrank the article that is the actual source.

### 4.2 Retrievers

**BM25.** rank-bm25 0.2.2 (BM25Okapi, k1 = 1.5, b = 0.75) over word tokens with Turkish-aware
lowercasing (I becomes ı, İ becomes i) and no stemming. The Snowball Turkish stemmer makes known errors
on this vocabulary ("devam" becomes "deva"), so stemming is left out.

**Dense.** multilingual-e5-base (revision d1287505) with its `query:` and `passage:` prefixes,
normalised embeddings and cosine similarity. The model reads at most 512 tokens. 43 of the 914 articles
(4.7%) are longer, so 3.0% of the article-condition text is never seen by the model. No window exceeds
the limit (the longest has 287 tokens). This is a known handicap of article chunks with this model.

The indexed text of every chunk is its document title, a line break and the chunk text. The title
separates documents that reuse the same article titles, such as the fifteen departmental internship
rules.

### 4.3 System and demo

The experiment isolates one design choice. The system around it answers questions over the whole
knowledge base, web pages included. It searches article chunks with e5, gives the language model the
five best document chunks and the two best web chunks, and asks it to answer only from these numbered
sources, cite them, and say it does not know when they do not contain the answer. The model is
Qwen3-8B in 4-bit on a free Colab T4. Answers for the demo questions are generated in advance and
matched to the live retrieval by the hash of the prompt. Answer generation is not part of the research
question and is evaluated on the dev set only (appendix A).

### 4.4 Compute

All retrieval runs on a laptop CPU (Intel i7-8750H). The GPU of this machine is faulty and is not used.
Encoding both experiment indexes with e5 takes 988 s once and is cached afterwards. BM25 indexes build
in under a second. A full baseline run from a fresh clone, including preprocessing and e5 encoding,
took 928 s. Answer generation for 51 questions takes 9 to 13 minutes on a Colab T4.

## 5 Experimental setup

### 5.1 Metric

The primary metric is evidence Recall@5. A question's evidence counts as found if its characters lie
entirely inside the union of the top 5 chunks that come from the gold document. The test looks at
character offsets, so it means the same in both conditions. An evidence sentence that a window
boundary splits needs both windows in the top 5. The same sentence in another document does not count,
because the system has to cite the right source. For multi-article questions the score is the share of
evidence found. We also report Recall@1, Recall@10 and MRR@10, where a question's rank is the first
rank at which all its evidence is covered. Unanswerable questions have no evidence and are left out of
retrieval metrics.

### 5.2 Question sets

The primary set holds the answerable questions whose gold chunks all lie in the 49 article-structured
PDFs: 106 test questions. These are the questions the chunking can affect. We also report the all-PDF
set (123 test questions), which adds questions answered in the other PDFs.

### 5.3 Statistics and decision rule

For each retriever we compute the mean per-question difference, article minus window, with a 95%
percentile interval from a paired bootstrap over questions (10,000 resamples, seed 0). An exact
McNemar test on hits at Recall@5 serves as a check. The answer to the research question is "no" for a
retriever if the interval contains zero. With 106 questions the interval spans about ±9 points when
20% of questions disagree, so smaller differences will be reported as not distinguishable. This rule
was fixed in the proposal on 21 October, before any test result.

### 5.4 Protocol

The knowledge base was frozen on 7 November and the test set on 11 November. The experiment script
checks the test set against its frozen hash and refuses to run the method on the test set before the
final run. Until then only the baseline ran on test (for the mid-project report). All development,
including the analyses in sections 7 and 8 on dev, used the dev set only. The method runs on the test
set once, together with the ablation.

### 5.5 Ablation and further analyses

**Ablation.** We remove the document-title prefix from both conditions. If article chunks win only
with the title, the gain comes from identifying the document rather than from the boundaries (claim
C3).

**Split analysis.** To separate the metric from retrieval, we also score with a lenient rule: an
evidence sentence counts as found if any chunk that overlaps it is retrieved. The lenient rule is
applied to both conditions.

### 5.6 Reproducibility

The repository is public (github.com/Byomer1021/mevzuat-rag). One command, `uv run python
scripts/tablo.py`, rebuilds the baseline table from a fresh clone, including preprocessing. We checked
this on a fresh clone and got the same table. Versions: Python 3.12.10, torch 2.7.1 (CPU),
sentence-transformers 6.1.0, rank-bm25 0.2.2, multilingual-e5-base revision d1287505. Knowledge base
`b3c7d85cce08`, chunks `2b5af885972a`, test set `b4bae07e3a80`. BM25 and e5 are deterministic on CPU,
and the bootstrap uses seed 0.

## 6 Results

The method ran on the test set once, on 28 November, from a clean commit. As a check, the window
condition of this run returned the same ranked list as the frozen baseline for every test question.

| system | R@1 | R@5 | R@10 | MRR@10 |
|---|---|---|---|---|
| BM25, windows (baseline) | 0.142 [0.075, 0.208] | 0.274 [0.193, 0.358] | 0.335 [0.250, 0.425] | 0.186 [0.122, 0.256] |
| BM25, articles (method) | 0.212 [0.137, 0.288] | 0.377 [0.288, 0.467] | 0.462 [0.368, 0.557] | 0.262 [0.189, 0.337] |
| e5, windows (baseline) | 0.189 [0.118, 0.264] | 0.429 [0.340, 0.519] | 0.571 [0.472, 0.660] | 0.275 [0.207, 0.345] |
| e5, articles (method) | 0.321 [0.236, 0.406] | 0.618 [0.528, 0.703] | 0.698 [0.613, 0.778] | 0.394 [0.317, 0.472] |

*Table 3. Evidence recall on the primary test set (n = 106), mean and 95% bootstrap interval.*

| retriever | article − window, R@5 | McNemar (article only / window only) | answer |
|---|---|---|---|
| BM25 | +0.104 [+0.033, +0.179] | 15 / 4, p = 0.019 | yes |
| e5 | +0.189 [+0.085, +0.288] | 26 / 7, p = 0.001 | yes |

*Table 4. Paired differences on the primary set.*

The answer to the research question is yes for both retrievers. Article chunks retrieve the answer
sentence more often, and both intervals stay above zero. The gain is larger with the dense retriever,
which supports claim C1. Claim C2 predicted no distinguishable difference with BM25. It is refuted
under our primary metric: BM25 gains 10.4 points. The other metrics move the same way, and on the
all-PDF set (n = 123) the differences are +8.9 [+2.4, +15.4] for BM25 and +16.7 [+7.7, +25.6] for e5.

On the dev set (37 questions, one author) BM25 had shown no gain (−2.7 points). We had written C2 from
that observation. The test set, with three authors and almost three times as many questions, decided
otherwise, as the protocol says it should.

## 7 Error analysis

An error is a question whose evidence is not fully inside the top 5. Rules on the retrieved list assign
each error to the first matching category, and we checked examples by hand.

| category | BM25 windows | BM25 articles | e5 windows | e5 articles |
|---|---|---|---|---|
| multi-article question, only part of the evidence found | 6 | 6 | 5 | 7 |
| evidence split across windows, one part found | 8 | 0 | 9 | 0 |
| right document, wrong chunk | 16 | 13 | 18 | 9 |
| look-alike document (another unit, older version) | 9 | 5 | 8 | 7 |
| guides, FAQ PDFs and curricula fill the top 5 | 37 | 42 | 16 | 14 |
| rules on another topic | 4 | 3 | 7 | 7 |
| **all errors** | **80** | **69** | **63** | **44** |

*Table 5. Errors at R@5 on the primary test set.*

Two categories explain most of the gain. Split evidence disappears by construction, since an article
is never cut. With e5, "right document, wrong chunk" halves (18 to 9). The title tells the retriever
which document, and a whole article is easier to match to a question than a window holding half of one
rule and half of the next. BM25's largest category grows instead: long FAQ and guide PDFs that repeat
the question's words fill the top five. Those chunks are the same in both conditions, so chunking
cannot fix them.

**How much of the gain is the metric?** In 25 of the 106 questions a window boundary splits the
evidence sentence. Our metric then needs both windows in the top 5, while an article needs one chunk.
To measure this effect we also scored with a lenient rule, defined on the dev set before the test run:
evidence counts as found if any chunk that overlaps it is retrieved.

| retriever | strict (primary) | lenient [95%] | McNemar, lenient |
|---|---|---|---|
| BM25 | +0.104 | +0.019 [−0.047, +0.090] | 8 / 7, p = 1.000 |
| e5 | +0.189 | +0.099 [0.000, +0.194] | 19 / 10, p = 0.136 |

*Table 6. Article − window difference at R@5 under the strict and the lenient rule.*

Under the lenient rule the BM25 gain disappears and the e5 gain halves. Its interval starts at exactly
zero, so by our rule it is not distinguishable. We read both numbers together. The strict rule is the
one we fixed in advance, and it matters for question answering: a window that holds half of a rule
hands the language model half of the answer. The lenient rule is generous to windows, because a
fragment may not answer the question. What it shows is where the gain comes from. Much of it is not a
better ranking but the fact that an article keeps the answer sentence whole.

**Remaining errors and possible fixes.** With the best configuration (articles and e5), 44 of the 106
questions still miss part of their evidence at R@5. Most are not near misses. In 9 of them the full
evidence appears at ranks 6 to 10, and in 35 it is not in the top 10 at all. The errors have several
sources.

- *FAQ pages, guides and curricula* (14 questions). Student words such as AKTS, course or application
  occur on hundreds of curriculum and FAQ pages, which crowd out the regulation. Keeping these sources
  in a separate pool, as the demo already does for web pages, could help.
- *Multi-article questions.* Nine of the ten miss at least one of their articles, since both must reach
  the top 5. Retrieving per sub-question would address this.
- *Right document, wrong article* (9) and *look-alike documents* (7). The regulation for students who
  entered before 2017 repeats many articles of the current one. Filtering by the student's entry year
  would remove it from most searches.
- *Vocabulary mismatch* (7 questions retrieve an article on another topic). Students say "büt" and
  "final", the regulation says "D sınavı" and "yarıyıl sonu sınavı". Rewriting the question into the
  regulation's terms before retrieval is a cheap fix to try.
- *Long articles.* In 9 of the 44 misses the gold article exceeds e5's 512-token input. In 3 of them
  the answer sentence lies beyond the cut, so the model never reads it. Splitting long articles into
  their numbered paragraphs would keep each rule whole and short.

None of these fixes was tested. They are directions for future work, and the frozen test set cannot be
used to tune them.

## 8 Ablation

We removed the document-title prefix from both conditions and ran the test set once more.

| retriever | windows | articles | article − window [95%] | McNemar |
|---|---|---|---|---|
| BM25, no title | 0.236 | 0.354 | +0.118 [+0.052, +0.193] | 14 / 3, p = 0.013 |
| e5, no title | 0.311 | 0.458 | +0.146 [+0.057, +0.241] | 20 / 6, p = 0.009 |

*Table 7. R@5 without the document-title prefix, primary test set.*

Articles still win with both retrievers, so claim C3 holds: the gain does not come only from
identifying the document. The title helps both conditions, and with e5 it helps articles more
(−16.0 points without it, against −11.8 for windows). Under the lenient rule the e5 difference without
the title is +7.5 [−1.9, +17.0] and no longer distinguishable.

On the dev set this ablation pointed the other way: the e5 difference fell to +9.5 points and its
interval included zero. As with C2, the larger test set reversed a dev observation. We report both
because the reversal is itself a finding about how little 37 questions from one author can tell.

## 9 Limitations

**Scope.** The comparison rests on one test set and 106 compared questions. They come from 28 of the 49
article-structured documents, and 44 of them involve the undergraduate regulation. Institutions whose
regulations have longer articles, or questions of another kind, may behave differently.

**Windows without overlap.** Our windows do not overlap, so that both conditions have the same number of
chunks. Many systems use overlapping windows, which would split fewer answer sentences, the source of
much of the gain. We did not test them.

**Retrievers.** We used two retrievers and changed nothing about them. A Turkish-specific embedder, a
model with a longer input, or a reranker could narrow or widen the difference.

**One credited source.** The metric credits only the labelled gold chunk. The agreement study found
another valid source for about three to four of 40 questions, so the reported recall is a lower bound
for both conditions.

**Dev set and claims.** The dev set had one author and 37 compared questions. Two of the predictions we
wrote from it (C2 and C3) were reversed on the test set. Nothing was tuned on the test set, but the
claims themselves were shaped by dev observations.

**Test set construction.** Some question topics came from a brainstorming list, and reference answers
were corrected during review (section 3.3). Reference answers do not enter the retrieval metric.

**Answer generation.** The language model was evaluated on the dev set only, by one scorer who also
wrote the questions (appendix A). The chosen model answers most questions that have no answer in the
knowledge base. The demo shows answers generated in advance and cannot answer new questions.

**Freshness.** The knowledge base was frozen on 7 November 2026. Web pages were not crawled again, and
regulations change.

## References

agirgol. 2026. turkish-legal-retrieval. GitHub repository,
https://github.com/agirgol/turkish-legal-retrieval (accessed 28 November 2026).

Antonio Jimeno Yepes, Yao You, Jan Milczek, Sebastian Laverde, and Renyu Li. 2024. Financial Report
Chunking for Effective Retrieval Augmented Generation. arXiv:2402.05131.

Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich
Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, Sebastian Riedel, and Douwe Kiela. 2020.
Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. In Advances in Neural Information
Processing Systems (NeurIPS 2020). arXiv:2005.11401.

Nicholas Pipitone and Ghita Houir Alami. 2024. LegalBench-RAG: A Benchmark for Retrieval-Augmented
Generation in the Legal Domain. arXiv:2408.10343.

Renyi Qu, Ruixuan Tu, and Forrest Sheng Bao. 2025. Is Semantic Chunking Worth the Computational Cost?
In Findings of the Association for Computational Linguistics: NAACL 2025, pages 2155–2177.

Markus Reuter, Tobias Lingenberg, Rūta Liepiņa, Francesca Lagioia, Marco Lippi, Giovanni Sartor, Andrea
Passerini, and Burcu Sayin. 2025. Towards Reliable Retrieval in RAG Systems for Large Legal Datasets.
In Proceedings of the 7th Natural Legal Language Processing Workshop (NLLP 2025), co-located with
EMNLP 2025. arXiv:2510.06999.

Stephen Robertson and Hugo Zaragoza. 2009. The Probabilistic Relevance Framework: BM25 and Beyond.
Foundations and Trends in Information Retrieval, 3(4):333–389.

Liang Wang, Nan Yang, Xiaolong Huang, Linjun Yang, Rangan Majumder, and Furu Wei. 2024. Multilingual E5
Text Embeddings: A Technical Report. arXiv:2402.05672.

## Appendix

**A. Answer generation (dev).** The system's language model was chosen on the dev set. We generated
answers for all 51 dev questions with Qwen3-4B-Instruct-2507 (16-bit) and Qwen3-8B (4-bit) on a free
Colab T4, from the sources the demo would retrieve, and scored 153 answers by hand. Answers from the
different models and settings were mixed in one table with the model names hidden. A correct answer
scored 1, a partial one 0.5 and a wrong one 0.

| | 4B, 3 + 2 sources | 4B, 5 + 2 sources | 8B, 3 + 2 sources |
|---|---|---|---|
| score, 43 answerable questions | 0.535 [0.419, 0.651] | 0.581 [0.453, 0.709] | 0.686 [0.558, 0.802] |
| fully correct | 16 | 20 | 25 |
| fully correct when the evidence was among the sources | 10 / 20 | 15 / 25 | 17 / 20 |
| "I don't know" on the 8 unanswerable questions | 5 | 4 | 2 |

*Table 8. Manual scoring of generated answers on the dev set. "3 + 2" means three document chunks and
two web chunks.*

Qwen3-8B was more accurate on answerable questions (+0.151 [+0.035, +0.267] over the 4B model in the
same setting). The smaller model declined more often, both when it should and when it should not.
The demo uses Qwen3-8B with five document chunks and two web chunks. That combination was generated but
not scored.

**B. Who did what.** [DRAFT, to be confirmed by the team.]

- Ömer Can Atlı: knowledge base and preprocessing, chunking, the experiment pipeline, the demo, the dev
  set (51 questions) and 14 test questions, scoring of the generated answers.
- Muhammed Korkmaz: 86 test questions, 20 second labels for the agreement study.
- Veysel Cemaloğlu: 50 test questions, 20 second labels for the agreement study.
- Ahmet Eren İncir: [to be filled in by the team].

**C. AI tools.** [DRAFT, to be confirmed by the team.] 
We used Claude (Anthropic) through Claude Code as a coding and writing assistant. Under the team's
direction it wrote and tested code, ran the measurements the team designed, checked the test set's
reference answers against the regulations and corrected some of them, and drafted the text of this
report. Language models were also used to suggest some question topics. Team members wrote every
question, chose every evidence sentence, scored the generated answers and supplied the second labels
for the agreement study.
