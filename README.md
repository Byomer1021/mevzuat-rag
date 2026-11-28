# mevzuat-rag

**Üniversite yönetmeliklerine sorulan Türkçe soruları ilgili madde ve sayfayı
göstererek yanıtlayan bir RAG sistemi. Projenin asıl çıktısı, hangi tasarım
kararının sonucu ne kadar değiştirdiğinin ölçümü.**

*A Turkish retrieval-augmented QA system over university regulations that
cites the article and page it answers from, plus a controlled measurement of
the chunking choice behind it: article chunks against the same number of
fixed-length windows.*

---

## Durum

GTÜ'de NLP dersi projesi (CSE 484), 19 Ekim - 17 Aralık 2026, dört kişilik
ekip. Test seti 11 Kasım'da donduruldu, yöntem test setinde bir kez koşuldu,
final raporu hazır: [docs/raporlar/final.md](docs/raporlar/final.md), IEEE
biçiminde PDF [docs/raporlar/ieee/final.pdf](docs/raporlar/ieee/final.pdf).
Kim ne yaptı raporun Ek B'sinde.

**Çevrimiçi demo:** [huggingface.co/spaces/byomer1021/mevzuat-rag](https://huggingface.co/spaces/byomer1021/mevzuat-rag).
Arama e5 ile canlı. Dil modeli orada çalışmıyor: 51 geliştirme sorusunun
cevabını Qwen3-8B önceden üretti (K-027), başka sorulara maddeler ve sayfaları
gelir. Paket `scripts/space_paketle.py` ile kurulur, Dockerfile `space/` altında.

Buradaki her sayının kaynağı [docs/olcumler.md](docs/olcumler.md).
Ölçülmemiş sayı yazılmaz.

## Sonuç

Araştırma sorusunun cevabı **evet, iki arama yönteminde de.** Madde sınırından
bölmek, aynı sayıda 721 karakterlik pencereye göre kanıt cümlesini ilk 5
sonuçta daha sık getiriyor ve farkın %95 aralığı iki yöntemde de sıfırın
üstünde. Test seti elle yazılmış 150 soru (sha256 `b4bae07e3a80`). Ana küme,
kanıtı madde düzenindeki 49 PDF'te olan 106 soru.

| arama | pencere R@5 | madde R@5 | fark [%95] | McNemar (yalnız madde / yalnız pencere) |
|---|---|---|---|---|
| BM25 | 0.274 | 0.377 | +0.104 [+0.033, +0.179] | 15 / 4, p = 0.019 |
| e5 (multilingual-e5-base) | 0.429 | 0.618 | +0.189 [+0.085, +0.288] | 26 / 7, p = 0.001 |

Tam tablo (R@1, R@10, MRR@10, aralıklar): [results/sonuc.md](results/sonuc.md),
[olcumler §21](docs/olcumler.md).

- **Belge adı öneki olmadan** sonuç değişmiyor: BM25 +0.118 [+0.052, +0.193],
  e5 +0.146 [+0.057, +0.241].
- **Kanıtı herhangi bir PDF'te olan 123 soruda** da aynı: BM25 +0.089, e5
  +0.167, iki aralık da sıfırın üstünde.
- **Kazancın bir kısmı kesimden.** Pencereler 106 sorunun 25'inde kanıt
  cümlesini ikiye bölüyor. Kanıtın herhangi bir parçasının yettiği gevşek
  ölçütte BM25 farkı +0.019 [-0.047, +0.090] ile sıfırdan ayrılmıyor, e5
  farkı +0.099 [+0.000, +0.194] ile tam sınırda
  ([results/bolunme/](results/bolunme/), [olcumler §15](docs/olcumler.md)).
- **Etiket uyumu.** Soruları yazmamış iki ekip üyesi 40 soruyu yeniden
  etiketledi. Cevaplanabilirlikte Cohen's κ 0.76 (40'ta 37). İkisinin de
  cevap bulduğu soruların %87'sinde en az bir ortak madde var
  ([results/uyum.md](results/uyum.md), [olcumler §22](docs/olcumler.md)).
- **Cevap üretimi (dev, elle ve model adları gizli puanlandı).** Cevaplı 43
  soruda Qwen3-8B 0.686, Qwen3-4B 0.535. Demo 8B ile çalışıyor
  ([olcumler §20](docs/olcumler.md)).

**Kalan hatalar ve sınırlar.**

- En iyi düzende (e5, madde) bile 106 sorunun 44'ünde kanıt ilk 5'te tam
  değil. En büyük grup: rehberler, SSS PDF'leri ve öğretim planları
  yönetmeliği dışarı itiyor (14 soru). Sonra doğru belgede yanlış madde (9) ve
  başka birimin ya da eski sürümün benzer kuralı (7)
  ([results/hata/e5-test-madde.md](results/hata/e5-test-madde.md)).
- Örtüşen pencereler denenmedi. Madde, örtüşen pencereleri de geçer demiyoruz.
- Model, belgelerin cevaplamadığı 8 dev sorusunun yalnız 2'sinde "bilmiyorum"
  dedi. Cevapları tek kişi puanladı. Demonun kendi düzeni (5 belge + 2 web
  parçası) üretildi ama puanlanmadı.
- Tek üniversite, tek test seti.

## Bilgi tabanı

- **114 kaynak:** 56 GTÜ yönetmelik/yönergesi (Kalite Ofisi dizininden,
  yürürlükteki revizyon), YÖK geçiş yönetmeliği, site taramasından seçilen 31
  esas/rehber/SSS belgesi, 21 programın güncel öğretim planı, akademik
  takvim, 141 öğrenci formunun kataloğu ve web içeriği (31 SSS sayfası, 127
  konu sayfası, bu yılın 43 duyurusu).
- 40 birimin sitesi tarandı: 4824 duyuru, 3253 dosya envantere girdi
  ([olcumler §7](docs/olcumler.md)). Sitede yönergelerin eski
  revizyonlarına 12 bağlantı var.
- 109 PDF'te kodlama bozulması 0, kişisel veri izi 0. Taranmış tek belge
  (Uçak Müh. planı) dışarıda.
- Madde başlıkları belgeden belgeye farklı yazılmış: tireli, noktalı,
  ayraçsız, harfli alt madde ("12a"), ek ve geçici madde. Madde yapısındaki
  52 belgede numara boşluğu yok.
- Bilgi tabanı 5537 parçaya bölündü: 914 madde, 2409 paragraf, 1914 web,
  150 takvim, 141 form. Kapsama, sayfa aralığı, kimlik çakışması ve
  kişisel veri denetimi temiz.
- Yoğun arama modelinin (multilingual-e5-base) 512 token girdisini madde
  koşulunda 43 madde aşıyor, sabit koşulda hiçbir parça
  ([olcumler §11](docs/olcumler.md)).
- Aynı sayıda sabit uzunluklu parçayla (721 karakter, 922'ye karşı 923)
  maddelerin %60.1'i bölünüyor, sabit parçaların %61.8'i birden çok maddeye
  değiyor ([olcumler §10](docs/olcumler.md)).

Ayrıntılar: [olcumler §2-10](docs/olcumler.md).

## Araştırma sorusu

> ≥150 elle yazılmış öğrenci sorusunda, mevzuatı madde sınırından bölmek,
> aynı sayıda sabit uzunluklu parçaya göre, cevabın geçtiği cümleyi ilk 5
> sonuçta daha sık getiriyor mu? BM25 ve yoğun arama için ayrı ayrı.
> **Hayır:** farkın %95 eşleştirilmiş bootstrap aralığı sıfırı içeriyorsa.

Değişen tek şey parça sınırları: aynı belgeler, aynı parça sayısı, aynı
belge adı öneki, aynı sorular. "Bulundu" ölçütü parçalamadan bağımsız: her
soruda maddeden birebir alınmış kanıt cümlesi, getirilen parçaların içinde
tamamen var mı ([K-022](docs/kararlar.md)). Öneri metni:
[docs/oneri.md](docs/oneri.md).

Sistemin kendisi (kaynak gösteren cevap, "bilmiyorum") demo; kök bulma,
hibrit arama ve cevap kalitesi ek ölçümler ([on-rapor §5](docs/on-rapor.md)).

## Dokümantasyon

Proje adım adım kayıt altında tutuluyor. Nasıl tutulduğu:
[docs/README.md](docs/README.md).

| belge | ne var |
|---|---|
| [proje-tanimi.md](docs/proje-tanimi.md) | başlangıçta verilen tanım: hedef, veri, yöntem, plan |
| [on-rapor.md](docs/on-rapor.md) | tanımın gerçek kısıtlara oturtulmuş hali, kapsam, açık sorular, takvim |
| [oneri.md](docs/oneri.md) | dersin öneri formuna giden metin (İngilizce) |
| [olcumler.md](docs/olcumler.md) | numaralı ölçüm günlüğü; her sayının kaynağı burada |
| [raporlar/final.md](docs/raporlar/final.md) | final raporu (İngilizce), IEEE biçiminde PDF'i [raporlar/ieee/](docs/raporlar/ieee/) altında |
| [kararlar.md](docs/kararlar.md) | tasarım kararları ve gerekçeleri |
| [soru-yazma.md](docs/soru-yazma.md) | test seti sorularını yazma kuralları ve aracı |
| [gunluk/](docs/gunluk/) | gün gün ne yapıldı, ne çıktı, sırada ne var |

## Kurulum

Python 3.12 ve [uv](https://docs.astral.sh/uv/) gerekir.

```powershell
# C'de yer azsa önbellekleri D'ye alın: torch (cu118) ~2.7 GB,
# gömme modelleri model başına 1-2 GB.
$env:UV_CACHE_DIR = "D:\.cache\uv"

uv sync --all-extras
copy .env.example .env        # HF_HOME burada

uv run python scripts/ortam_kontrol.py
uv run pytest
```

torch, CUDA 11.8 derlemesinden kuruluyor; GTX 1080 (Pascal) ve CUDA 12.0'a
kadar destekleyen sürücüyle çalışan seçenek bu. Gerekçesi
[kararlar.md, K-002](docs/kararlar.md).

## Dizin yapısı

Test seti sorusu yazma aracı ([rehber](docs/soru-yazma.md)):

```powershell
uv run streamlit run app/soru_yaz.py
```

Demo: soru sorulur, bulunan maddeler sayfa ve PDF bağlantısıyla gösterilir.
Cevaplar Colab'da önceden üretilir (K-027). Paketteki sorular sorulunca cevap
kaynak numaralarıyla gelir, başka sorularda yalnız kaynaklar gösterilir.

```powershell
uv run python scripts/demo_dizin.py        # e5 dizini, bir kez (CPU'da uzun sürer)
uv run streamlit run app/demo.py
$env:DEMO_ARAMA = "bm25"; uv run streamlit run app/demo.py   # e5'siz, anında açılır

# önceden üretilmiş cevaplarla (Colab'dan inen dosya results/cevap/ham/ altında)
$env:DEMO_URETICI = "mevzuat_rag.hazir_cevap:uret"
$env:DEMO_CEVAPLAR = "results/cevap/ham/dev-e5-demo-b5w2__Qwen3-8B.jsonl"
uv run streamlit run app/demo.py
```

Cevap üretimi (Colab, K-005): `uv run python scripts/istem_paketi.py --arama e5
--secim demo` paketi yazar, [notebooks/cevap_uret.ipynb](notebooks/cevap_uret.ipynb)
Colab'da cevaplar, `uv run python scripts/cevap_ozet.py <paket> <cevaplar>` ölçer.

```
app/
  demo.py            demo: soru → kaynaklar (→ dil modeli bağlanınca cevap)
  soru_yaz.py        test seti sorusu yazma aracı (Streamlit)
  soru_defteri.html  ekip için aynı araç, tarayıcıda, kurulumsuz (K-024)
data/
  kaynaklar.csv      bilgi tabanındaki her belge: kod, revizyon, URL, sha256
  raw/               indirilen PDF'ler ve takvim TSV'si (depoda)
  raw/dizin/         GTÜ Kalite Ofisi dizininin çekildiği günkü hali
  processed/         temizlenmiş metin ve parçalar (yeniden üretilir, depoda değil)
  testset/           etiketli soru-cevap seti (depoda)
docs/                rapor, ölçüm, karar ve günlük kayıtları
results/             ölçümlerin ham çıktısı (JSON/CSV)
scripts/
  kaynaklar.py       dizin, indirme, güncellik kontrolü
  metin_katmani.py   PDF metin katmanı ölçümü (olcumler §3)
  onisle.py          temizlik + parçalama + denetim; madde ve sabit kümesi (olcumler §4, §10)
  ilk_bakis.py       iki koşulun yapısal farkı ve gösterim sorusu (olcumler §10)
  deney.py           araştırma sorusunun deneyi: iki koşul, BM25 / e5, bootstrap (K-022)
  token_olcum.py     yoğun arama modelinin 512 token sınırını aşan parçalar (olcumler §11)
  soru_al.py         Soru Defteri'nden gelen soruları denetleyip test setine katar
  istem_paketi.py    cevap üretimi için Colab'a gidecek istem paketi (K-005)
  cevap_ozet.py      Colab'dan dönen cevapları ölçer, elle puanlama tablosu çıkarır
  kor_puanlama.py    cevapları model ve düzen adı gizli, karışık sırada Excel'de puanlatır
  demo_dizin.py      demonun e5 dizinini önceden kurar
  demo_arama.py      demonun kaynak seçimi: doğru madde modele ne sıklıkla gidiyor (dev)
  space_paketle.py   Hugging Face Space paketi (build/space/), çevrimiçi demo
  soru_defteri_veri.py  Soru Defteri sayfasının parça verisi
  oneri_docx.py      docs/oneri.md'yi dersin öneri formuna (docx) yazar
  ortam_kontrol.py   ortam ve GPU ölçümü (olcumler §1)
  testset_kontrol.py test setinin şema denetimi ve dağılımı
  tablo.py           sonuç tablosu tek komutla (dondurulmuş test seti, baseline)
  hata_analizi.py    kaçan soruları kategorilere ayırır (results/hata/)
  sonuc_tablosu.py   son koşunun tablosu, yeniden arama yapmadan (results/sonuc.md)
  uyum.py            etiket uyumu: 40 soruluk örneklem, ikinci etiketler, κ (K-026)
  bolunme.py         madde kazancının ne kadarı kanıtın bölünmemesinden (olcumler §15)
  tara.py, envanter.py, web_secim.py   site taraması ve web içeriği (olcumler §7-8)
src/mevzuat_rag/
  madde.py           madde başlığı tanıyıcı (11 biçim)
  onisleme.py        PDF'ten temiz sayfa metni, kalite formu başlığı atılır
  parcalama.py       madde bazlı, paragraf, sabit uzunluklu, takvim, web, form
  arama.py           BM25 (Türkçe küçük harf, isteğe bağlı kök) ve e5 yoğun arama; belge adı öneki
  deney.py           deneyin dizini, soru kümeleri, iki koşulun karşılaştırması
  uretim.py          cevap istemi, kaynak künyesi, cevaptan atıf ve "bilmiyorum" ayrıştırma
  cevap.py           üretilen cevapların ölçümü
  demo.py            demonun akışı: bütün bilgi tabanında arama, istem, takılabilir dil modeli
  degerlendirme.py   kanıt kapsamı, Recall@k, MRR, eşleştirilmiş bootstrap, McNemar
  testset.py         test seti şeması (kanıt alıntısı dahil), denetim, dağılım
  kisisel.py, formlar.py, web.py       kişisel veri taraması, form süzgeci, web metni
notebooks/
  cevap_uret.ipynb   Colab'da açık modelle cevap üretimi
tests/
```

> Bu sistem resmî danışmanlık değildir. Cevaplar ilgili yönetmelik maddesiyle
> birlikte verilir; bağlayıcı olan yönetmeliğin kendisidir.
