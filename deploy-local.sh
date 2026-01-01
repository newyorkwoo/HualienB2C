#!/bin/bash

# 花蓮商家網 - Docker 本地部署腳本

set -e  # 遇到錯誤立即退出

echo "=================================="
echo "花蓮商家網 - Docker 本地部署"
echo "=================================="
echo ""

# 顏色定義
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# 函數：打印成功訊息
print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

# 函數：打印警告訊息
print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

# 函數：打印錯誤訊息
print_error() {
    echo -e "${RED}✗${NC} $1"
}

# 函數：打印步驟
print_step() {
    echo -e "\n${GREEN}==>${NC} $1"
}

# 檢查 Docker 是否安裝
print_step "檢查 Docker 環境"
if ! command -v docker &> /dev/null; then
    print_error "Docker 未安裝，請先安裝 Docker"
    exit 1
fi
print_success "Docker 已安裝"

if ! command -v docker-compose &> /dev/null; then
    print_error "Docker Compose 未安裝，請先安裝 Docker Compose"
    exit 1
fi
print_success "Docker Compose 已安裝"

# 檢查 Docker 是否運行
if ! docker info &> /dev/null; then
    print_error "Docker 未運行，請先啟動 Docker"
    exit 1
fi
print_success "Docker 正在運行"

# 停止並移除舊容器
print_step "清理舊容器"
docker-compose down 2>/dev/null || true
print_success "舊容器已清理"

# 構建鏡像
print_step "構建 Docker 鏡像"
print_warning "這可能需要幾分鐘時間..."
docker-compose build --no-cache
print_success "鏡像構建完成"

# 啟動服務
print_step "啟動服務"
docker-compose up -d
print_success "服務已啟動"

# 等待服務就緒
print_step "等待服務就緒"
echo "等待 PostgreSQL..."
sleep 5

# 檢查服務狀態
print_step "檢查服務狀態"
if docker-compose ps | grep -q "Up"; then
    print_success "所有服務正在運行"
else
    print_error "部分服務啟動失敗"
    docker-compose ps
    exit 1
fi

# 執行資料庫遷移
print_step "執行資料庫遷移"
print_warning "初始化資料庫..."

# 等待 PostgreSQL 完全就緒
sleep 3

# 創建資料庫遷移
echo "創建資料庫遷移..."
docker-compose exec -T backend alembic revision --autogenerate -m "Initial migration" 2>/dev/null || {
    print_warning "遷移文件可能已存在，跳過創建"
}

# 執行遷移
echo "執行資料庫遷移..."
docker-compose exec -T backend alembic upgrade head
print_success "資料庫遷移完成"

# 顯示服務信息
print_step "部署完成！"
echo ""
echo "=================================="
echo "服務訪問地址："
echo "=================================="
echo ""
echo "🌐 前端應用:    http://localhost:5173"
echo "🔧 後端 API:    http://localhost:8000"
echo "📚 API 文檔:    http://localhost:8000/api/docs"
echo "📊 ReDoc:       http://localhost:8000/api/redoc"
echo "🗄️  PostgreSQL:  localhost:5432"
echo "💾 Redis:       localhost:6379"
echo ""
echo "=================================="
echo "管理命令："
echo "=================================="
echo ""
echo "查看日誌:       docker-compose logs -f"
echo "查看後端日誌:   docker-compose logs -f backend"
echo "查看前端日誌:   docker-compose logs -f frontend"
echo "停止服務:       docker-compose stop"
echo "重啟服務:       docker-compose restart"
echo "完全移除:       docker-compose down -v"
echo ""
echo "=================================="
echo "測試建議："
echo "=================================="
echo ""
echo "1. 訪問前端: http://localhost:5173"
echo "2. 訪問 API 文檔: http://localhost:8000/api/docs"
echo "3. 測試整合: http://localhost:5173/integration-test"
echo ""
print_success "部署成功！享受使用吧！ 🎉"
echo ""
