FROM python:3.11-slim


WORKDIR /app


# Bring in requirements first for better caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt


COPY app.py ./


# Gunicorn runs Flask app on 0.0.0.0:5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]