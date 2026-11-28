---
title: GTÜ Mevzuat Asistanı
emoji: 📜
colorFrom: indigo
colorTo: gray
sdk: docker
app_port: 8501
pinned: false
short_description: Turkish QA over GTÜ regulations, citing article and page
---

# GTÜ Mevzuat Asistanı

GTÜ yönetmeliklerine sorulan Türkçe sorulara, dayandığı madde ve sayfayla
cevap veren bir RAG sisteminin demosu. NLP dersi (CSE 484) için dört kişilik
ekip projesi.

- **Arama canlı.** multilingual-e5-base, bütün bilgi tabanında (114 kaynak,
  5537 parça). Her soruya ilgili maddeler, sayfaları ve PDF bağlantısı gelir.
- **Cevaplar önceden üretildi.** Bu ücretsiz CPU'da dil modeli çalışmıyor.
  Listedeki 51 sorunun cevabını Qwen3-8B üretti. Bu cevaplar tek tek
  denetlenmedi, bazıları yanlış. Başka sorulara cevap değil, kaynaklar gelir.
- Resmî danışmanlık değildir. Bağlayıcı olan yönetmeliğin kendisidir.

Kod, ölçümler ve rapor: [github.com/Byomer1021/mevzuat-rag](https://github.com/Byomer1021/mevzuat-rag)

*A demo of a Turkish RAG system over GTÜ's regulations. Search runs live with
multilingual-e5-base. Answers were generated in advance by Qwen3-8B for 51
questions. Other questions get the matching articles and pages.*
