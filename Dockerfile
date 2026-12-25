FROM python:3.13-slim
WORKDIR /app
COPY analytics/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY analytics/ .
USER 65532
ENV ANALYTICS_HOST=0.0.0.0
CMD ["python","server.py"]
