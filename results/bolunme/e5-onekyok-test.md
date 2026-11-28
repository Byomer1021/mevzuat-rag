# Bölünme analizi: e5-onekyok-test

Kaynak `results\deney\e5-onekyok-test.json`, küme birincil, n = 106, R@5. Kanıtı pencere sınırında bölünen soru: 25 (madde koşulunda 0).

| ölçüt | madde | sabit | fark [95%] | McNemar (yalnız madde / yalnız sabit, p) |
|---|---|---|---|---|
| sıkı (kanıt tam kapsanmalı) | 0.458 [0.368, 0.547] | 0.311 [0.226, 0.396] | +0.146 [+0.057, +0.241] | 20 / 6, p = 0.009 |
| gevşek (örtüşen bir parça yeter) | 0.458 [0.368, 0.547] | 0.382 [0.292, 0.472] | +0.075 [-0.019, +0.170] | 17 / 11, p = 0.345 |

Sıkı ölçütte yalnız maddenin bulduğu 20 sorudan kanıtı bölünmüş olan: 7 (q055, q069, q084, q102, q103, q193, q198).
