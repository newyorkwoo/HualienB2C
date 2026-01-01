# 多階段構建優化
FROM python:3.11-slim as builder

WORKDIR /app

# 安裝系統依賴
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# 複製需求文件
COPY requirements.txt requirements-dev.txt ./
COPY requirements-cache.txt ./

# 安裝 Python 依賴到 /install 目錄
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt -r requirements-dev.txt && \
    pip install --no-cache-dir --prefix=/install -r requirements-cache.txt || true

# 第二階段：運行時鏡像
FROM python:3.11-slim

WORKDIR /app

# 只安裝運行時需要的系統依賴
RUN apt-get update && apt-get install -y \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# 從 builder 階段複製已安裝的 Python 包
COPY --from=builder /install /usr/local

# 複製應用程式
COPY . .

# 創建非 root 用戶
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# 暴露端口
EXPOSE 8000

# 生產環境啟動命令（不使用 --reload）
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
