#!/bin/bash

# 花蓮商家網 - 智能停止腳本

set -e

echo "🛑 花蓮商家網 - 停止服務"
echo "================================"
echo ""

# 顏色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 檢查臨時配置文件是否存在
TEMP_COMPOSE_FILE="docker-compose.temp.yml"

if [ -f "$TEMP_COMPOSE_FILE" ]; then
    echo "📋 使用臨時配置文件停止服務..."
    docker-compose -f $TEMP_COMPOSE_FILE down
    echo ""
    echo -e "${GREEN}✅ 使用自定義 Port 的服務已停止${NC}"
    
    # 詢問是否刪除臨時文件
    read -p "是否刪除臨時配置文件? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -f $TEMP_COMPOSE_FILE
        rm -f .env.ports
        echo -e "${GREEN}✅ 臨時文件已刪除${NC}"
    fi
else
    echo "📋 使用預設配置文件停止服務..."
    docker-compose down
    echo ""
    echo -e "${GREEN}✅ 服務已停止${NC}"
fi

echo ""
echo "================================"
echo "✅ 停止完成！"
echo "================================"
echo ""
