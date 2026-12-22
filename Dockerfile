FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY notifications ./notifications
EXPOSE 8080
CMD ["python", "-m", "flask", "--app", "notifications.app", "run", "--host", "0.0.0.0", "--port", "8080"]
