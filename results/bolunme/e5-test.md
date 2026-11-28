# Bölünme analizi: e5-test

Kaynak `results\deney\e5-test.json`, küme birincil, n = 106, R@5. Kanıtı pencere sınırında bölünen soru: 25 (madde koşulunda 0).

| ölçüt | madde | sabit | fark [95%] | McNemar (yalnız madde / yalnız sabit, p) |
|---|---|---|---|---|
| sıkı (kanıt tam kapsanmalı) | 0.618 [0.528, 0.703] | 0.429 [0.340, 0.519] | +0.189 [+0.085, +0.288] | 26 / 7, p = 0.001 |
| gevşek (örtüşen bir parça yeter) | 0.618 [0.528, 0.703] | 0.519 [0.425, 0.608] | +0.099 [+0.000, +0.194] | 19 / 10, p = 0.136 |

Sıkı ölçütte yalnız maddenin bulduğu 26 sorudan kanıtı bölünmüş olan: 11 (q055, q058, q084, q102, q103, q124, q125, q160, q193, q198, q199).
