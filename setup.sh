#!/bin/bash

# 顏色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 檢查是否為支援的作業系統
check_os() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo -e "${GREEN}檢測到 Linux 作業系統${NC}"
        PM="apt-get"
        if [ -f /etc/redhat-release ]; then
            PM="yum"
        fi
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        echo -e "${GREEN}檢測到 macOS 作業系統${NC}"
        if ! command -v brew &> /dev/null; then
            echo -e "${YELLOW}正在安裝 Homebrew...${NC}"
            /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
        fi
        PM="brew"
    else
        echo -e "${RED}不支援的作業系統: $OSTYPE${NC}"
        exit 1
    fi
}

# 安裝系統依賴
install_dependencies() {
    echo -e "${YELLOW}正在安裝系統依賴...${NC}"
    if [ "$PM" = "apt-get" ]; then
        sudo apt-get update
        sudo apt-get install -y python3 python3-pip python3-venv ffmpeg
    elif [ "$PM" = "yum" ]; then
        sudo yum update
        sudo yum install -y python3 python3-pip python3-venv ffmpeg
    elif [ "$PM" = "brew" ]; then
        brew install python3 ffmpeg
    fi
}

# 設置 Python 虛擬環境
setup_venv() {
    echo -e "${YELLOW}正在設置 Python 虛擬環境...${NC}"
    # 檢查是否已存在虛擬環境
    if [ ! -d "venv" ]; then
        python3 -m venv venv
    fi
    
    # 啟動虛擬環境
    source venv/bin/activate || source venv/Scripts/activate
    
    # 更新 pip
    python -m pip install --upgrade pip
    
    # 安裝需求套件
    if [ -f "requirements.txt" ]; then
        pip install -r requirements.txt
    else
        echo -e "${RED}找不到 requirements.txt 文件${NC}"
        exit 1
    fi
}

# 主程序
echo -e "${GREEN}開始設置 YouTube 音樂下載器...${NC}"

# 檢查作業系統
check_os

# 安裝系統依賴
install_dependencies

# 設置 Python 虛擬環境
setup_venv

echo -e "${GREEN}設置完成！${NC}"
echo -e "${YELLOW}使用方式：${NC}"
echo -e "1. 啟動虛擬環境：source venv/bin/activate"
echo -e "2. 執行程式：python download_video.py"