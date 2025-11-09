# Auto Music Downloader

簡短說明

這個小工具用來自動下載音樂或影片檔案（範例專案）。主要入口為 `download_video.py`，專案附有 `requirements.txt` 與 `setup.sh` 以協助安裝相依套件。

主要功能
- 使用 Python 腳本下載媒體檔案
- 可透過 `requirements.txt` 安裝所需套件

先決條件
- Python 3.8+ 已安裝
- 建議建立虛擬環境（venv/conda）

快速安裝
1. 建立並啟用虛擬環境（選擇其一）
   - python -m venv .venv
   - source .venv/bin/activate
2. 安裝套件
   - pip install -r requirements.txt
或執行提供的安裝腳本：
   - bash setup.sh

使用方式（範例）
- 直接執行主要腳本：
  - python download_video.py

注意事項
- 此專案為簡易範例；請在使用前確認 `download_video.py` 的參數與行為。
- 下載媒體時請遵守版權與服務條款。

貢獻
- 歡迎提出問題（issue）或 PR

授權
- 未特別指定時請視為 MIT-like 授權（請自行補上正式授權條款）。

---
檔案：`download_video.py`, `requirements.txt`, `setup.sh`
