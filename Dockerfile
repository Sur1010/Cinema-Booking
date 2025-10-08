FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir --upgrade pip
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1

CMD alembic upgrade head && uvicorn main:app --host ${APP_HOST:-0.0.0.0} --port ${APP_PORT:-8000}
