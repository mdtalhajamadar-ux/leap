from python:3.11-slim
WORKDIR /app
copy . .
CMD["python","leap.py"]