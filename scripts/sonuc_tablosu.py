"""Son koşunun sonuç tablosu: test setinde yöntem, taban sistem ve ablasyon.

    uv run python scripts/sonuc_tablosu.py

Yeniden arama yapmaz. `deney.py --bolum test --son` çıktılarını okur
(results/deney/{bm25,e5}[-onekyok]-test.json) ve results/sonuc.md yazar.
Koşuyu baştan üretmek için (README): her arama için
`uv run python scripts/deney.py --bolum test --son --arama bm25|e5 [--onek-yok]`.
"""

import json
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
OLCULER = ("R@1", "R@5", "R@10", "MRR@10")
ADLAR = {"bm25": "BM25", "e5": "e5 (multilingual-e5-base)"}


def oku(ad: str) -> dict | None:
    yol = KOK / "results" / "deney" / f"{ad}.json"
    return json.loads(yol.read_text(encoding="utf-8")) if yol.exists() else None


def aralik(a: dict) -> str:
    return f"{a['ortalama']:.3f} [{a['alt']:.3f}, {a['ust']:.3f}]"


def fark(f: dict) -> str:
    return f"{f['fark']:+.3f} [{f['alt']:+.3f}, {f['ust']:+.3f}]"


def kume_tablosu(sonuclar: dict[str, dict], kume: str) -> list[str]:
    ilk = next(iter(sonuclar.values()))["sonuclar"][kume]
    md = [f"n = {ilk['n']}", "",
          "| system | " + " | ".join(OLCULER) + " |", "|---|" + "---|" * len(OLCULER)]
    for arama, r in sonuclar.items():
        s = r["sonuclar"][kume]
        for kosul, etiket in (("sabit", "721-character windows (baseline)"), ("madde", "article chunks (method)")):
            md.append(f"| {ADLAR[arama]} + {etiket} | " + " | ".join(aralik(s["aralik"][kosul][o]) for o in OLCULER)
                      + " |")
    md += ["", ("| retriever | article − window, R@5 [95%] | MRR@10 [95%] | McNemar R@5 (article only / window only, p) | "
               "answer |"), "|---|---|---|---|---|"]
    for arama, r in sonuclar.items():
        s = r["sonuclar"][kume]
        f, m = s["fark"]["R@5"], s["mcnemar_R@5"]
        cevap = "no (interval contains zero)" if f["alt"] <= 0 <= f["ust"] else (
            "yes, articles better" if f["alt"] > 0 else "windows better")
        md.append(f"| {ADLAR[arama]} | {fark(f)} | {fark(s['fark']['MRR@10'])} | "
                  f"{m['yalniz_a']} / {m['yalniz_b']}, p = {m['p']:.3f} | {cevap} |")
    return md


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ana = {a: r for a in ("bm25", "e5") if (r := oku(f"{a}-test"))}
    ablasyon = {a: r for a in ("bm25", "e5") if (r := oku(f"{a}-onekyok-test"))}
    if not ana:
        sys.exit("son koşu yok: önce deney.py --bolum test --son")
    r0 = next(iter(ana.values()))
    md = ["# Final results on the frozen test set", "",
          (f"Test set frozen {r0['test_dondurma']['tarih']} ({r0['test_dondurma']['n']} questions, sha256 "
          f"{r0['test_dondurma']['ozet'][:12]}). Knowledge base {r0['bilgi_tabani_surumu']}, chunks "
          f"{r0['parca_surumu']}. Mean evidence recall, 95% paired-bootstrap interval over questions "
          "(10,000 resamples, seed 0). The research question's answer is \"no\" for a retriever if the "
          "R@5 difference interval contains zero."), "",
          "## Primary set (evidence in the 49 article-structured PDFs)", "", *kume_tablosu(ana, "birincil"), "",
          "## All-PDF set", "", *kume_tablosu(ana, "tum_pdf")]
    if ablasyon:
        md += ["", "## Ablation: no document-title prefix (primary set)", "", *kume_tablosu(ablasyon, "birincil")]
    (KOK / "results" / "sonuc.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
