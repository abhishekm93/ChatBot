# Dockerfile.clip_faiss - Full pipeline
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy app files
COPY app.py .
COPY knowledge_base.py .
COPY data/ ./data/

# Install full pipeline dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir \
    streamlit==1.28.0 \
    pillow==10.0.0 \
    numpy==1.24.3 \
    torch==2.0.1 \
    torchvision==0.15.2 \
    openai-clip==1.0.1 \
    faiss-cpu==1.7.4

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]