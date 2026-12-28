FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_CREATE=false

ARG INSTALL_DEV=false

RUN python -m venv /opt/poetry \
    && /opt/poetry/bin/pip install poetry==2.5.3 \
    && ln -s /opt/poetry/bin/poetry /usr/local/bin/poetry

WORKDIR /app/src

COPY pyproject.toml poetry.lock ./

RUN if [ "$INSTALL_DEV" = "true" ]; then \
        poetry install --with dev --no-root; \
    else \
        poetry install --only main --no-root; \
    fi \
    && rm -rf /root/.cache/pypoetry

RUN groupadd --gid 10001 app \
    && useradd --uid 10001 --gid app --create-home app \
    && chown app:app /app/src

COPY --chown=app:app . .

USER app

EXPOSE 8000

CMD ["python", "-m", "transaction_api_service"]
