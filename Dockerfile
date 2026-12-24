FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Playwright에 든 Node.js가 쓰는데 slim 이미지에는 없다.
RUN apt-get update && apt-get install -y --no-install-recommends libatomic1

# 코드가 바뀌어도 라이브러리와 브라우저는 다시 받지 않게 먼저 설치한다.
COPY pyproject.toml ./
RUN mkdir -p src/qa_pipeline && touch src/qa_pipeline/__init__.py \
    && pip install --no-cache-dir -e . \
    && playwright install --with-deps --only-shell chromium \
    && rm -rf /var/lib/apt/lists/*

COPY . .
ENTRYPOINT ["python", "-m", "qa_pipeline"]
