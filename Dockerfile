# Small official Python image keeps the build quick.
FROM python:3.12-slim
WORKDIR /app

# Copy requirements first so Docker can cache the install step.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY code/ code/
COPY data/ data/
EXPOSE 5000
CMD ["python", "code/app.py"]