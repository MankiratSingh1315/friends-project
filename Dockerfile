FROM python:3.13-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Install dependencies
COPY Pipfile Pipfile.lock ./
RUN pip install --upgrade pipenv \
    && pipenv install --deploy --system \
    && rm -rf /root/.cache/pip

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]