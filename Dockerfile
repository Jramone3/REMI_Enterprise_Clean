FROM python:3.10-slim

WORKDIR /app

# Crear usuario no root para seguridad en producción
RUN useradd -m -u 1000 remi && \
    chown -R remi:remi /app

USER remi

COPY --chown=remi:remi requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

COPY --chown=remi:remi . .

ENV PATH="/home/remi/.local/bin:$PATH"
ENV PYTHONPATH="/app"

EXPOSE 8000

CMD ["python3", "core/remi_orchestrator.py"]
