#!/bin/bash

# 花蓮商家網 - 快速啟動腳本

echo "=================================="
echo "花蓮商家網 - 快速啟動"
echo "=================================="
echo ""

# 檢查是否在專案根目錄
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo "❌ 錯誤：請在專案根目錄執行此腳本"
    exit 1
fi

# 函數：啟動後端
start_backend() {
    echo "🔧 啟動後端服務..."
    cd backend
    
    # 檢查虛擬環境
    if [ ! -d "venv" ]; then
        echo "📦 創建 Python 虛擬環境..."
        python3 -m venv venv
    fi
    
    # 啟動虛擬環境
    source venv/bin/activate
    
    # 安裝依賴
    if [ ! -f "venv/.installed" ]; then
        echo "📦 安裝 Python 依賴..."
        pip install -r requirements.txt -r requirements-dev.txt
        touch venv/.installed
    fi
    
    # 檢查資料庫是否初始化
    if [ ! -d "alembic/versions" ] || [ -z "$(ls -A alembic/versions)" ]; then
        echo "🗄️  初始化資料庫..."
        alembic revision --autogenerate -m "Initial migration"
        alembic upgrade head
    fi
    
    echo "✅ 後端準備完成"
    echo "🚀 啟動後端伺服器..."
    uvicorn app.main:app --reload &
    BACKEND_PID=$!
    
    cd ..
}

# 函數：啟動前端
start_frontend() {
    echo "🎨 啟動前端服務..."
    cd frontend
    
    # 安裝依賴
    if [ ! -d "node_modules" ]; then
        echo "📦 安裝 Node.js 依賴..."
        npm install
    fi
    
    echo "✅ 前端準備完成"
    echo "🚀 啟動前端開發伺服器..."
    npm run dev &
    FRONTEND_PID=$!
    
    cd ..
}

# 函數：清理進程
cleanup() {
    echo ""
    echo "🛑 停止服務..."
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null
    fi
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null
    fi
    echo "✅ 服務已停止"
    exit 0
}

# 捕獲 Ctrl+C
trap cleanup INT TERM

# 主流程
echo "選擇啟動模式："
echo "1) 完整啟動（前端 + 後端）"
echo "2) 僅啟動後端"
echo "3) 僅啟動前端"
echo "4) 使用 Docker Compose"
echo ""
read -p "請選擇 (1-4): " choice

case $choice in
    1)
        start_backend
        sleep 3
        start_frontend
        ;;
    2)
        start_backend
        ;;
    3)
        start_frontend
        ;;
    4)
        echo "🐳 使用 Docker Compose 啟動..."
        docker-compose up
        exit 0
        ;;
    *)
        echo "❌ 無效的選擇"
        exit 1
        ;;
esac

echo ""
echo "=================================="
echo "✅ 服務啟動成功！"
echo "=================================="
echo ""
echo "📍 訪問地址："
echo "   前端: http://localhost:5173"
echo "   後端: http://localhost:8000"
echo "   API 文檔: http://localhost:8000/api/docs"
echo "   整合測試: http://localhost:5173/integration-test"
echo ""
echo "按 Ctrl+C 停止服務"
echo ""

# 保持腳本運行
wait
