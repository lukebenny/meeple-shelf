# As a Hokie, I will conduct myself with honor and integrity at all times. I will not lie,
# cheat, or steal, nor will I accept the actions of those who do.
#
# During the preparation of this assignment, Luke Benny used Claude in writing the
# code,tests and documentation in this project. After using this tool, I reviewed and edited
# the content as needed to ensure its accuracy and take full responsibility for the content
# in relation to grading.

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