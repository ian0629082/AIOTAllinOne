# 🚀 AIoT Temperature & Humidity Monitor

LIVE DEMO : https://aiot-new-five.vercel.app/
> 基於 Python Flask 輕量級後端與 K-Nearest Neighbors (KNN) 機器學習模型，具備即時溫濕度折線圖、手動與自動模擬感測器控制器，以及健康警告指標的 AIoT 智慧監控平台。

[![GitHub 授權條款](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![歡迎提交 PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

### 🤖 由 Antigravity Agent 產生

> **⚠️ 重要說明**：此 `README.md` 由 **Antigravity IDE AI Agent** 自動建立並維護。此文件結構專門用於產生主要的 **GitHub README** 專案首頁，並根據程式碼中的中繼資料，確保相依套件資訊與安裝說明保持在最新狀態。

---

## 📝 目錄

- [關於專案](#-關於專案)
- [專案架構](#-專案架構)
- [開始使用](#-開始使用)
- [部署方式](#-部署方式)
- [使用方式](#-使用方式)

---

## 🔍 關於專案

本專案經過三個階段迭代開發完成：
1. **第一階段 (PHP + SQLite3 + Highcharts)**：建立底層 SQLite3 資料庫與基礎的即時 Highcharts 溫濕度折線圖。
2. **第二階段 (Flask Backend Migration)**：將 PHP API 服務重構為 Python Flask 後端，提供更安全、高效的 `/api/add_data` 與 `/api/get_data` 端點。
3. **第三階段 (AI/ML Health Forecast)**：訓練純 Python K-Nearest Neighbors (KNN) 機器學習模型，實現即時健康狀態預測（顯示 Comfort、Moderate、Heat Stroke Risk 等健康警報字樣並配上對應的卡片動態亮色外框）。

---

## 📂 專案架構

```text
AIoTNew/
├── api/
│   └── index.py            # Vercel Serverless Function 進入點
├── openspec/               # OpenSpec SDD 架構設計文件
│   ├── archive/            # 歷史階段變更歸檔 (ON-00001, ON-00002, ON-00003)
│   ├── specs/
│   │   └── sensors.md      # 最新系統 API & 資料表契約規範
│   └── project.md          # 專案概覽文件
├── app.py                  # Python Flask 後端主程式 (提供 REST API)
├── index.html              # 前端 Glassmorphism 儀表板 & 控制面板
├── train_model.py          # KNN 分類器模型訓練腳本 (產出 json 模型權重)
├── health_classifier.json  # 序列化後的 KNN 分類器權重檔
├── health_data.csv         # 機器學習訓練用健康狀態對照數據集
├── requirements.txt        # Python 相依套件宣告檔
├── vercel.json             # Vercel 部署設定檔
├── logs.md                 # 專案變更日誌
├── init_db.php             # 遺留的 PHP 資料庫初始腳本 (Phase 1)
├── addData.php             # 遺留的 PHP 資料寫入 API (Phase 1)
├── getData.php             # 遺留 of PHP 資料讀取 API (Phase 1)
├── README.md               # 專案說明書
├── ending.sh               # 開發階段收尾自動化指令檔
└── startup.sh              # 專案啟動引導指令檔
```

---

## 🏁 開始使用

### 前置需求
- Python 3.8+ (本專案完全以純 Python KNN 實作演算法，**不依賴任何外部 C 語言機器學習庫如 scikit-learn**，避免 Windows DLL 載入衝突)

### 安裝步驟

1. 安裝相依套件：
```bash
pip install -r requirements.txt
```

2. 啟動 Flask 伺服器：
```bash
python app.py
```

3. 打開瀏覽器訪問 `http://127.0.0.1:5000/` 即可開啟監控平台。

---

## 🎮 使用方式

* **Dashboard (儀表板)**：
  - 左側面板可手動設定溫濕度，點選 **Log Sensor Data** 送入資料庫。
  - 開啟 **Auto Simulator** 開關可啟動感測器模擬器，每 5 秒自動記錄一次隨機數值。
  - 右側會即時在折線圖上更新兩條曲線，且 **AI Health Forecast** 會即時給予動態顏色的健康建議。
* **Data Logs (日誌記錄)**：
  - 檢視資料庫中儲存的所有歷史紀錄，包含每次寫入時的 AI 預測結果。

---

## 🚀 部署方式 (Vercel)

本專案已支援 Vercel 一鍵式快速部屬：
1. 將專案上傳至您的 GitHub。
2. 在 Vercel 匯入該儲存庫，Vercel 將自動偵測 Python 環境，並使用 `vercel.json` 與 `api/index.py` 作為 Serverless 進入點自動部署。
3. *備註：在 Vercel Serverless 環境下，資料庫會自動建立在唯讀區之外的 `/tmp/aiotdb.db`。*

---
Last Updated: 2026-07-28 15:23:45
