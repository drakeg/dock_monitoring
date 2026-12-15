FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --uid 10001 --create-home portal && mkdir /data && chown portal:portal /data
COPY . .
USER portal
EXPOSE 8080
CMD ["waitress-serve", "--listen=0.0.0.0:8080", "--call", "app:create_app"]
