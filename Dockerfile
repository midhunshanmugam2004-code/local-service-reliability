FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /app

# Run as a non-root user inside the container.
RUN useradd --create-home --uid 10001 appuser

COPY app/ ./app/

USER appuser

EXPOSE 8000

CMD ["python", "-m", "app.server"]
