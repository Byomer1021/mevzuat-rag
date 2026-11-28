"""Hugging Face Space paketini kurar: build/space/ (çevrimiçi demo, K-027).

    uv run python scripts/space_paketle.py
    hf upload byomer1021/mevzuat-rag build/space . --repo-type space

Pakette demonun çalışması için gerekenler var, fazlası yok: paket kodu, demo,
madde koşulunun parçaları, kaynak listesi, e5 vektörleri (yeniden hesaplanmasın
diye), istem paketi ve önceden üretilmiş cevaplar. Ham PDF'ler girmez, demo
kaynağı GTÜ'deki adresinden açar. Dockerfile, requirements ve Space kartı
space/ altında.
"""

import hashlib
import shutil
from pathlib import Path

from mevzuat_rag.arama import E5, gomme_metni
from mevzuat_rag.demo import bilgi_tabani

KOK = Path(__file__).resolve().parents[1]
HEDEF = KOK / "build" / "space"
CEVAPLAR = "results/cevap/ham/dev-e5-demo-b5w2__Qwen3-8B.jsonl"
DOSYALAR = [
    "app/demo.py",
    "data/processed/parcalar_madde.jsonl",
    "data/kaynaklar.csv",
    "results/onisleme.json",
    "results/istem/dev-e5-demo-b5w2.jsonl",
    CEVAPLAR,
]


def vektor_dosyasi() -> Path:
    """YogunDizin'in önbellek adı: model ve dizine giren metinlerin özeti."""
    bt = bilgi_tabani(KOK)
    metinler = ["passage: " + gomme_metni(p, bt.adlar) for p in bt.parcalar]
    ozet = hashlib.sha256("\x00".join([E5, *metinler]).encode()).hexdigest()[:16]
    yol = KOK / ".cache" / "gomme" / f"{E5.replace('/', '__')}_{ozet}.npy"
    if not yol.exists():
        raise SystemExit(f"e5 vektörleri yok: {yol.name}. Önce: uv run python scripts/demo_dizin.py")
    return yol


def main():
    if HEDEF.exists():
        shutil.rmtree(HEDEF)
    shutil.copytree(KOK / "src" / "mevzuat_rag", HEDEF / "src" / "mevzuat_rag",
                    ignore=shutil.ignore_patterns("__pycache__"))
    for d in DOSYALAR:
        (HEDEF / d).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(KOK / d, HEDEF / d)
    # Hub repoda .cache/ altına dosya kabul etmiyor: gomme/'ye konur, Dockerfile
    # imajda demonun beklediği .cache/gomme/'ye taşır.
    v = vektor_dosyasi()
    (HEDEF / "gomme").mkdir(parents=True)
    shutil.copy2(v, HEDEF / "gomme" / v.name)
    for f in (KOK / "space").iterdir():
        shutil.copy2(f, HEDEF / f.name)
    toplam = sum(f.stat().st_size for f in HEDEF.rglob("*") if f.is_file())
    print(f"  {HEDEF.relative_to(KOK)}: {sum(1 for f in HEDEF.rglob('*') if f.is_file())} dosya, "
          f"{toplam / 1e6:.1f} MB, vektörler {v.name}")


if __name__ == "__main__":
    main()
