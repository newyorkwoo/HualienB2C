#!/bin/bash

# 花蓮商家網 - 智能啟動腳本
# 自動檢測並使用可用的 Port

set -e

echo "🚀 花蓮商家網 - 智能啟動系統"
echo "================================"
echo ""

# 顏色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 檢測 port 是否被佔用的函數
check_port() {
    local port=$1
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1 ; then
        return 1  # Port 被佔用
    else
        return 0  # Port 可用
    fi
}

# 找到下一個可用 port 的函數
find_available_port() {
    local start_port=$1
    local port=$start_port
    
    while ! check_port $port; do
        port=$((port + 1))
        if [ $port -gt $((start_port + 100)) ]; then
            echo -e "${RED}❌ 無法找到可用的 port (已嘗試到 $port)${NC}"
            exit 1
        fi
    done
    
    echo $port
}

# 預設 port
DEFAULT_FRONTEND_PORT=5173
DEFAULT_BACKEND_PORT=8000
DEFAULT_POSTGRES_PORT=5432
DEFAULT_REDIS_PORT=6379

echo "🔍 正在檢測 Port 可用性..."
echo ""

# 檢測前端 port
if check_port $DEFAULT_FRONTEND_PORT; then
    FRONTEND_PORT=$DEFAULT_FRONTEND_PORT
    echo -e "${GREEN}✅ 前端 Port $FRONTEND_PORT 可用${NC}"
else
    FRONTEND_PORT=$(find_available_port $DEFAULT_FRONTEND_PORT)
    echo -e "${YELLOW}⚠️  Port $DEFAULT_FRONTEND_PORT 已被佔用，改用 Port $FRONTEND_PORT${NC}"
fi

# 檢測後端 port
if check_port $DEFAULT_BACKEND_PORT; then
    BACKEND_PORT=$DEFAULT_BACKEND_PORT
    echo -e "${GREEN}✅ 後端 Port $BACKEND_PORT 可用${NC}"
else
    BACKEND_PORT=$(find_available_port $DEFAULT_BACKEND_PORT)
    echo -e "${YELLOW}⚠️  Port $DEFAULT_BACKEND_PORT 已被佔用，改用 Port $BACKEND_PORT${NC}"
fi

# 檢測 PostgreSQL port
if check_port $DEFAULT_POSTGRES_PORT; then
    POSTGRES_PORT=$DEFAULT_POSTGRES_PORT
    echo -e "${GREEN}✅ PostgreSQL Port $POSTGRES_PORT 可用${NC}"
else
    POSTGRES_PORT=$(find_available_port $DEFAULT_POSTGRES_PORT)
    echo -e "${YELLOW}⚠️  Port $DEFAULT_POSTGRES_PORT 已被佔用，改用 Port $POSTGRES_PORT${NC}"
fi

# 檢測 Redis port
if check_port $DEFAULT_REDIS_PORT; then
    REDIS_PORT=$DEFAULT_REDIS_PORT
    echo -e "${GREEN}✅ Redis Port $REDIS_PORT 可用${NC}"
else
    REDIS_PORT=$(find_available_port $DEFAULT_REDIS_PORT)
    echo -e "${YELLOW}⚠️  Port $DEFAULT_REDIS_PORT 已被佔用，改用 Port $REDIS_PORT${NC}"
fi

echo ""
echo "================================"
echo "📋 使用的 Port 配置："
echo "--------------------------------"
echo -e "  前端 (Vue):        ${BLUE}$FRONTEND_PORT${NC}"
echo -e "  後端 (FastAPI):    ${BLUE}$BACKEND_PORT${NC}"
echo -e "  PostgreSQL:        ${BLUE}$POSTGRES_PORT${NC}"
echo -e "  Redis:             ${BLUE}$REDIS_PORT${NC}"
echo "================================"
echo ""

# 創建臨時的 docker-compose 配置文件
TEMP_COMPOSE_FILE="docker-compose.temp.yml"

cat > $TEMP_COMPOSE_FILE <<EOF
version: '3.8'

services:
  # PostgreSQL 資料庫（含 PostGIS 擴充）
  postgres:
    image: postgis/postgis:15-3.3
    container_name: hualien_postgres
    environment:
      POSTGRES_DB: hualien_b2c
      POSTGRES_USER: hualien_user
      POSTGRES_PASSWORD: hualien_password
      PGDATA: /var/lib/postgresql/data
    ports:
      - "${POSTGRES_PORT}:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: [ "CMD-SHELL", "pg_isready -U hualien_user -d hualien_b2c" ]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - hualien_network

  # Redis 快取
  redis:
    image: redis:7-alpine
    container_name: hualien_redis
    ports:
      - "${REDIS_PORT}:6379"
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes
    healthcheck:
      test: [ "CMD", "redis-cli", "ping" ]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - hualien_network

  # FastAPI 後端
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: hualien_backend
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    ports:
      - "${BACKEND_PORT}:8000"
    environment:
      - DATABASE_URL=postgresql://hualien_user:hualien_password@postgres:5432/hualien_b2c
      - SECRET_KEY=dev_secret_key_change_in_production_123456789
      - DEBUG=True
      - CORS_ORIGINS=http://localhost:${FRONTEND_PORT},http://localhost:3000
      - REDIS_HOST=redis
      - REDIS_PORT=6379
      - REDIS_DB=0
    volumes:
      - ./backend:/app
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
    networks:
      - hualien_network

  # Vue.js 前端
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile.dev
    container_name: hualien_frontend
    ports:
      - "${FRONTEND_PORT}:5173"
    environment:
      - VITE_API_BASE_URL=http://localhost:${BACKEND_PORT}/api/v1
    volumes:
      - ./frontend:/app
      - /app/node_modules
    command: npm run dev -- --host 0.0.0.0
    networks:
      - hualien_network

volumes:
  postgres_data:
  redis_data:

networks:
  hualien_network:
    driver: bridge
EOF

# 儲存 port 配置到環境變數文件
cat > .env.ports <<EOF
# 自動生成的 Port 配置
# 生成時間: $(date)
FRONTEND_PORT=${FRONTEND_PORT}
BACKEND_PORT=${BACKEND_PORT}
POSTGRES_PORT=${POSTGRES_PORT}
REDIS_PORT=${REDIS_PORT}
EOF

echo "💾 Port 配置已儲存到 .env.ports"
echo ""

# 停止現有容器（如果有）
echo "🛑 停止現有容器..."
docker-compose down 2>/dev/null || true
echo ""

# 使用臨時配置文件啟動服務
echo "🚀 正在啟動服務..."
docker-compose -f $TEMP_COMPOSE_FILE up -d

# 等待服務啟動
echo ""
echo "⏳ 等待服務啟動..."
sleep 5

# 檢查服務狀態
echo ""
echo "📊 服務狀態："
docker-compose -f $TEMP_COMPOSE_FILE ps

echo ""
echo "================================"
echo -e "${GREEN}✅ 啟動完成！${NC}"
echo "================================"
echo ""
echo "🌐 訪問網址："
echo "--------------------------------"
echo -e "  前端網站:    ${BLUE}http://localhost:${FRONTEND_PORT}${NC}"
echo -e "  後端 API:     ${BLUE}http://localhost:${BACKEND_PORT}${NC}"
echo -e "  API 文檔:     ${BLUE}http://localhost:${BACKEND_PORT}/api/docs${NC}"
echo -e "  PostgreSQL:   ${BLUE}localhost:${POSTGRES_PORT}${NC}"
echo -e "  Redis:        ${BLUE}localhost:${REDIS_PORT}${NC}"
echo "================================"
echo ""
echo "📝 測試帳號："
echo "  管理員: admin@hualien.com / admin123"
echo "  商家: dongdamen@hualien.com / merchant123"
echo ""
echo "💡 提示："
echo "  - 查看日誌: docker-compose -f $TEMP_COMPOSE_FILE logs -f"
echo "  - 停止服務: docker-compose -f $TEMP_COMPOSE_FILE down"
echo "  - Port 配置已儲存在 .env.ports 文件中"
echo ""
