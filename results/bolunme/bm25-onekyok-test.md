# Bölünme analizi: bm25-onekyok-test

Kaynak `results\deney\bm25-onekyok-test.json`, küme birincil, n = 106, R@5. Kanıtı pencere sınırında bölünen soru: 25 (madde koşulunda 0).

| ölçüt | madde | sabit | fark [95%] | McNemar (yalnız madde / yalnız sabit, p) |
|---|---|---|---|---|
| sıkı (kanıt tam kapsanmalı) | 0.354 [0.264, 0.443] | 0.236 [0.160, 0.316] | +0.118 [+0.052, +0.193] | 14 / 3, p = 0.013 |
| gevşek (örtüşen bir parça yeter) | 0.354 [0.264, 0.443] | 0.311 [0.226, 0.401] | +0.042 [-0.019, +0.108] | 8 / 6, p = 0.791 |

Sıkı ölçütte yalnız maddenin bulduğu 14 sorudan kanıtı bölünmüş olan: 9 (q068, q069, q084, q087, q103, q116, q124, q138, q198).
