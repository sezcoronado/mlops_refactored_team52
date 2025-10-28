
FROM python:3.10-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends     build-essential git curl && rm -rf /var/lib/apt/lists/*
COPY configs/requirements_full.txt /app/requirements.txt
RUN pip install --upgrade pip && pip install -r requirements.txt
COPY . /app
EXPOSE 8000
CMD ["uvicorn","src.proyecto.serve:app","--host","0.0.0.0","--port","8000"]
