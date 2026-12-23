FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends default-jre-headless graphviz plantuml && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY backend/requirements.txt /app/backend/requirements.txt
RUN pip install --no-cache-dir -r backend/requirements.txt
COPY backend /app/backend
COPY frontend/offline /app/frontend/offline
ENV PLANTUML_JAR=/usr/share/plantuml/plantuml.jar
WORKDIR /app/backend
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000"]
