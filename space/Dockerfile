# Hugging Face Space (Docker, ücretsiz CPU). Paket: scripts/space_paketle.py
FROM python:3.12-slim

# Spaces konteyneri uid 1000 ile çalıştırır
RUN useradd -m -u 1000 user
USER user
ENV HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH \
    HF_HOME=/home/user/.cache/huggingface \
    PYTHONPATH=/home/user/app/src
WORKDIR /home/user/app

# torch'un CPU derlemesi önce: yoksa sentence-transformers CUDA'lı torch'u çeker
RUN pip install --no-cache-dir --user --index-url https://download.pytorch.org/whl/cpu torch==2.7.1
COPY --chown=user requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# e5 imajın içinde: soğuk açılışta 1 GB indirilmesin
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('intfloat/multilingual-e5-base')"

ENV HF_HUB_OFFLINE=1 \
    DEMO_URETICI=mevzuat_rag.hazir_cevap:uret \
    DEMO_CEVAPLAR=results/cevap/ham/dev-e5-demo-b5w2__Qwen3-8B.jsonl \
    STREAMLIT_THEME_BASE=dark \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

COPY --chown=user . .
# e5 vektörleri: Hub .cache/ altına dosya kabul etmiyor, demo orada arıyor
RUN mkdir -p .cache && mv gomme .cache/gomme
EXPOSE 8501
# Dosya izleyici kapalı: transformers'ın tembel modüllerini tarayıp torchvision arıyor
CMD ["streamlit", "run", "app/demo.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true", "--server.fileWatcherType=none"]
