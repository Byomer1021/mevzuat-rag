# Bölünme analizi: bm25-test

Kaynak `results\deney\bm25-test.json`, küme birincil, n = 106, R@5. Kanıtı pencere sınırında bölünen soru: 25 (madde koşulunda 0).

| ölçüt | madde | sabit | fark [95%] | McNemar (yalnız madde / yalnız sabit, p) |
|---|---|---|---|---|
| sıkı (kanıt tam kapsanmalı) | 0.377 [0.288, 0.467] | 0.274 [0.193, 0.358] | +0.104 [+0.033, +0.179] | 15 / 4, p = 0.019 |
| gevşek (örtüşen bir parça yeter) | 0.377 [0.288, 0.467] | 0.358 [0.269, 0.453] | +0.019 [-0.047, +0.090] | 8 / 7, p = 1.000 |

Sıkı ölçütte yalnız maddenin bulduğu 15 sorudan kanıtı bölünmüş olan: 10 (q068, q069, q084, q087, q103, q116, q124, q138, q174, q198).
