#!/bin/bash
# Vercel 快速部署腳本

echo "🚀 花蓮商家網 - Vercel 部署助手"
echo "=================================="
echo ""

# 檢查是否安裝 Vercel CLI
if ! command -v vercel &> /dev/null; then
    echo "⚠️  未安裝 Vercel CLI"
    echo "正在安裝 Vercel CLI..."
    npm install -g vercel
fi

# 進入前端目錄
cd frontend || exit

echo ""
echo "📦 安裝依賴..."
npm install

echo ""
echo "🔨 構建專案..."
npm run build

echo ""
echo "✅ 構建完成！"
echo ""
echo "接下來的步驟："
echo "1. 運行 'vercel' 進行開發部署"
echo "2. 運行 'vercel --prod' 進行生產部署"
echo ""
echo "⚠️  部署前請確保："
echo "- 已設定 VITE_API_BASE_URL 環境變數"
echo "- 後端已部署到 Railway/Render"
echo "- Supabase 資料庫已設定"
echo ""

read -p "是否現在部署到 Vercel? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    vercel
fi
