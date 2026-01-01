#!/bin/bash
# Fly.io 快速部署腳本

set -e

echo "🚀 花蓮商家網 - Fly.io + Vercel 部署助手"
echo "=========================================="
echo ""

# 檢查是否安裝 Fly.io CLI
if ! command -v flyctl &> /dev/null; then
    echo "⚠️  未安裝 Fly.io CLI"
    echo "正在安裝 Fly.io CLI..."
    curl -L https://fly.io/install.sh | sh
    echo ""
    echo "✅ Fly.io CLI 安裝完成"
    echo "⚠️  請重新運行此腳本或執行: export FLYCTL_INSTALL=\"$HOME/.fly\""
    exit 0
fi

# 檢查是否已登入
echo "🔍 檢查 Fly.io 登入狀態..."
if ! flyctl auth whoami &> /dev/null; then
    echo "請先登入 Fly.io:"
    flyctl auth login
fi

echo ""
echo "📋 部署前檢查清單："
echo "=================================="
echo ""

# 檢查資料庫
read -p "✓ 是否已建立 Supabase 專案並啟用 PostGIS? (y/n) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ 請先完成 Supabase 設定（參考 SUPABASE_SETUP.md）"
    exit 1
fi

# 檢查環境變數
read -p "✓ 是否已準備好 DATABASE_URL 和 SECRET_KEY? (y/n) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ 請先準備環境變數"
    echo ""
    echo "需要設定："
    echo "1. DATABASE_URL（Supabase 連接字串）"
    echo "2. SECRET_KEY（32+ 字元的隨機字串）"
    exit 1
fi

echo ""
echo "🚀 開始部署後端到 Fly.io..."
echo "=================================="
cd backend

# 檢查是否已初始化
if [ ! -f "fly.toml" ]; then
    echo "📝 初始化 Fly.io 應用..."
    flyctl launch --no-deploy
else
    echo "✓ 檢測到 fly.toml 配置文件"
fi

echo ""
echo "🔐 設定環境變數（密鑰）..."
echo ""

read -p "輸入 DATABASE_URL: " DATABASE_URL
flyctl secrets set DATABASE_URL="$DATABASE_URL"

read -p "輸入 SECRET_KEY (32+ 字元): " SECRET_KEY
flyctl secrets set SECRET_KEY="$SECRET_KEY"

read -p "輸入 CORS_ORIGINS (例如 https://your-app.vercel.app): " CORS_ORIGINS
flyctl secrets set CORS_ORIGINS="$CORS_ORIGINS"

echo ""
echo "🏗️  部署應用到 Fly.io..."
flyctl deploy

echo ""
echo "✅ 後端部署完成！"
echo ""

# 獲取應用 URL
APP_URL=$(flyctl info --json | grep -o '"Hostname":"[^"]*' | cut -d'"' -f4)
if [ -n "$APP_URL" ]; then
    echo "🌐 後端 URL: https://$APP_URL"
    echo "📚 API 文檔: https://$APP_URL/docs"
    echo ""
fi

echo "📊 執行資料庫遷移..."
read -p "是否現在執行資料庫遷移? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "連接到應用..."
    flyctl ssh console -C "cd /app && alembic upgrade head && python init_db.py && python create_test_merchants.py"
    echo "✅ 資料庫初始化完成"
fi

echo ""
echo "🎉 部署成功！"
echo ""
echo "下一步："
echo "1. 測試後端 API: curl https://$APP_URL/health"
echo "2. 查看 API 文檔: https://$APP_URL/docs"
echo "3. 部署前端到 Vercel（使用 deploy-vercel.sh）"
echo "4. 在 Vercel 設定 VITE_API_BASE_URL=https://$APP_URL/api/v1"
echo ""
echo "查看日誌: flyctl logs"
echo "查看狀態: flyctl status"
echo ""
