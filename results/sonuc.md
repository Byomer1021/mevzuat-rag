# Final results on the frozen test set

Test set frozen 2026-11-11 15:18 (150 questions, sha256 b4bae07e3a80). Knowledge base b3c7d85cce08, chunks 2b5af885972a. Mean evidence recall, 95% paired-bootstrap interval over questions (10,000 resamples, seed 0). The research question's answer is "no" for a retriever if the R@5 difference interval contains zero.

## Primary set (evidence in the 49 article-structured PDFs)

n = 106

| system | R@1 | R@5 | R@10 | MRR@10 |
|---|---|---|---|---|
| BM25 + 721-character windows (baseline) | 0.142 [0.075, 0.208] | 0.274 [0.193, 0.358] | 0.335 [0.250, 0.425] | 0.186 [0.122, 0.256] |
| BM25 + article chunks (method) | 0.212 [0.137, 0.288] | 0.377 [0.288, 0.467] | 0.462 [0.368, 0.557] | 0.262 [0.189, 0.337] |
| e5 (multilingual-e5-base) + 721-character windows (baseline) | 0.189 [0.118, 0.264] | 0.429 [0.340, 0.519] | 0.571 [0.472, 0.660] | 0.275 [0.207, 0.345] |
| e5 (multilingual-e5-base) + article chunks (method) | 0.321 [0.236, 0.406] | 0.618 [0.528, 0.703] | 0.698 [0.613, 0.778] | 0.394 [0.317, 0.472] |

| retriever | article − window, R@5 [95%] | MRR@10 [95%] | McNemar R@5 (article only / window only, p) | answer |
|---|---|---|---|---|
| BM25 | +0.104 [+0.033, +0.179] | +0.076 [+0.023, +0.132] | 15 / 4, p = 0.019 | yes, articles better |
| e5 (multilingual-e5-base) | +0.189 [+0.085, +0.288] | +0.119 [+0.050, +0.189] | 26 / 7, p = 0.001 | yes, articles better |

## All-PDF set

n = 123

| system | R@1 | R@5 | R@10 | MRR@10 |
|---|---|---|---|---|
| BM25 + 721-character windows (baseline) | 0.138 [0.081, 0.203] | 0.289 [0.215, 0.370] | 0.358 [0.280, 0.439] | 0.190 [0.131, 0.253] |
| BM25 + article chunks (method) | 0.199 [0.134, 0.268] | 0.378 [0.297, 0.463] | 0.467 [0.382, 0.557] | 0.255 [0.192, 0.325] |
| e5 (multilingual-e5-base) + 721-character windows (baseline) | 0.183 [0.118, 0.248] | 0.451 [0.366, 0.537] | 0.589 [0.504, 0.675] | 0.277 [0.216, 0.342] |
| e5 (multilingual-e5-base) + article chunks (method) | 0.289 [0.211, 0.370] | 0.618 [0.533, 0.699] | 0.699 [0.618, 0.776] | 0.376 [0.307, 0.450] |

| retriever | article − window, R@5 [95%] | MRR@10 [95%] | McNemar R@5 (article only / window only, p) | answer |
|---|---|---|---|---|
| BM25 | +0.089 [+0.024, +0.154] | +0.066 [+0.019, +0.115] | 15 / 4, p = 0.019 | yes, articles better |
| e5 (multilingual-e5-base) | +0.167 [+0.077, +0.256] | +0.099 [+0.039, +0.159] | 27 / 7, p = 0.001 | yes, articles better |

## Ablation: no document-title prefix (primary set)

n = 106

| system | R@1 | R@5 | R@10 | MRR@10 |
|---|---|---|---|---|
| BM25 + 721-character windows (baseline) | 0.132 [0.075, 0.198] | 0.236 [0.160, 0.316] | 0.292 [0.212, 0.377] | 0.170 [0.108, 0.240] |
| BM25 + article chunks (method) | 0.170 [0.104, 0.241] | 0.354 [0.264, 0.443] | 0.415 [0.325, 0.509] | 0.230 [0.162, 0.300] |
| e5 (multilingual-e5-base) + 721-character windows (baseline) | 0.142 [0.080, 0.208] | 0.311 [0.226, 0.396] | 0.429 [0.335, 0.519] | 0.205 [0.143, 0.269] |
| e5 (multilingual-e5-base) + article chunks (method) | 0.250 [0.175, 0.330] | 0.458 [0.368, 0.547] | 0.575 [0.481, 0.665] | 0.322 [0.247, 0.400] |

| retriever | article − window, R@5 [95%] | MRR@10 [95%] | McNemar R@5 (article only / window only, p) | answer |
|---|---|---|---|---|
| BM25 | +0.118 [+0.052, +0.193] | +0.059 [+0.007, +0.113] | 14 / 3, p = 0.013 | yes, articles better |
| e5 (multilingual-e5-base) | +0.146 [+0.057, +0.241] | +0.117 [+0.052, +0.187] | 20 / 6, p = 0.009 | yes, articles better |
