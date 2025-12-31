FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    ca-certificates \
    curl \
    && rm -rf /var/lib/apt/lists/* 

RUN python -m pip install --upgrade pip

COPY app.py .

RUN pip install --no-cache-dir flask mysql-connector-python

CMD ["python", "app.py"]
