FROM python:3.12-slim
WORKDIR /app
COPY requirements.lock .
RUN pip install --no-cache-dir -r requirements.lock && playwright install --with-deps chromium
COPY . .
CMD ["uvicorn","demo_app:app","--host","0.0.0.0"]
