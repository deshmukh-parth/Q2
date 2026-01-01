FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY read_tips.py .
COPY tips.csv .

CMD ["python", "read_tips.py"]
