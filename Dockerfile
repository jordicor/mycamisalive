FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg ca-certificates libgl1 libglib2.0-0 tzdata \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN pip install --no-cache-dir .
ENV OPTICNERVE_HOME=/data
# Downloaded Whisper models stay in the data volume, so a 'docker compose run --rm' setup keeps them.
ENV HF_HOME=/data/cache/huggingface
ENTRYPOINT ["python", "-m", "mycamisalive.container"]
CMD ["start", "--provider", "gemini"]
