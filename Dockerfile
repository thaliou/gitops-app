FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir flask==3.0.3 gunicorn==23.0.0

COPY app/main.py .

# Utilisateur non-root (bonne pratique, compatible Pod Security "restricted")
RUN useradd --uid 10001 --no-create-home appuser
USER 10001

EXPOSE 8080
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "main:app"]
