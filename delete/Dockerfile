# -------- Stage 1: Builder --------
FROM python:3.10-slim AS builder

WORKDIR /app

# Install build dependencies
RUN apt-get update && apt-get install -y gcc

# Copy requirements and install
COPY delete/requirements.txt .
RUN pip install --user -r requirements.txt

# Copy app code and shared config
COPY delete/app.py .
COPY shared/db_config.py ./shared/db_config.py

# -------- Stage 2: Runtime --------
FROM python:3.10-slim

WORKDIR /app

# Copy installed packages
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH

# Copy app and shared config
COPY delete/app.py .
COPY shared/db_config.py ./shared/db_config.py

EXPOSE 5000
CMD ["python", "app.py"]

