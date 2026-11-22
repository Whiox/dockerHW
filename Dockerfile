
FROM python:3.12-slim

WORKDIR /app

COPY app/requirements.txt .

RUN ["pip", "install", "-r", "requirements.txt"]

COPY app/ .

EXPOSE "8000"

RUN useradd --uid 418 --create-home appuser
USER 418

CMD ["python", "app.py"]
