FROM python:3.12-slim
WORKDIR /app
COPY main.py index.html ./
RUN pip install fastapi uvicorn
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]