# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# install dependencies
COPY ./requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# copy code
COPY . .

# run uvicorn
ENV PYTHONPATH "${PYTHONPATH}:/app/src/"
CMD ["uvicorn", "main:app", "--reload", "--host", "0.0.0.0", "--port","8080"]
