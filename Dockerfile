ARG PYTHON_IMAGE=python:3.10-slim
FROM ${PYTHON_IMAGE}

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONPATH=/app

WORKDIR /app

RUN useradd -m -u 1000 remi && chown -R remi:remi /app
USER remi

COPY --chown=remi:remi requirements.txt .
RUN pip install --user -r requirements.txt

COPY --chown=remi:remi . .

ENV PATH="/home/remi/.local/bin:$PATH"
EXPOSE 8000

CMD ["uvicorn", "core.api_server:app", "--host", "0.0.0.0", "--port", "8000"]
