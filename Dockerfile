FROM python:3.13

RUN apt update && apt install -y --no-install-recommends \
    nodejs npm chromium \
    && apt clean \
    && rm -rf /var/lib/apt/lists/*

RUN npm install -g @mermaid-js/mermaid-cli --no-cache --no-audit --no-fund \
    && npm cache clean --force

WORKDIR /app

COPY requirements.txt .

RUN python3 -m venv /venv \
    && . /venv/bin/activate \
    && pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PUPPETEER_EXECUTABLE_PATH=/usr/bin/chromium

CMD ["/venv/bin/sanic", "cigsak-app", "-H0.0.0.0", "-p8000"]
