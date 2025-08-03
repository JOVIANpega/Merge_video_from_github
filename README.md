# 🎬 Merge Video from GitHub - V1.0 "vierge mideo"

這是一個整合了兩個熱門 GitHub 影片合併工具的 Python GUI 應用程式，提供 EXE 獨立執行版本。

## 🌟 版本資訊
- **版本**: V1.0 "vierge mideo"
- **發布日期**: 2025-08-03
- **支援系統**: Windows 10/11 (64位元)
- **檔案大小**: 約 11MB (EXE版本)

## 🔧 整合的工具

### 1. MP4-Merge (⭐ 86 stars)
- **特色**: 無損合併多個 .mp4 檔案
- **適用情境**: 相同裝置、相同設定下分割錄影的影片檔
- **優點**: 合併時不重新編碼，保留所有原始音訊與影片軌道資訊
- **GitHub**: [gyroflow/mp4-merge](https://github.com/gyroflow/mp4-merge)

### 2. VidMerger (⭐ 143 stars)
- **特色**: 基於 ffmpeg 的 CLI 工具
- **適用情境**: 批次影片合併，單一資料夾下快速操作
- **優點**: 可處理多種格式、自動跳 FPS 不一致問題、生成章節標題
- **GitHub**: [tgotwig/vidmerger](https://github.com/tgotwig/vidmerger)

## 📋 快速比較

| 項目 | MP4-Merge | VidMerger |
|------|-----------|-----------|
| **合併方式** | 無損合併（不重新編碼） | 基於 FFmpeg 重新編碼 |
| **支援格式** | 主要 MP4 | 多種格式 (mp4, avi, mkv 等) |
| **適合情境** | 拍攝分段影片後合併 | 批次影片合併 |
| **特殊功能** | 保留所有軌與 metadata | FPS 調整、章節標題生成 |

## 🎯 新功能特色 (V1.0)

### ✨ 自動檔名生成
- 自動填入輸出檔名：`第一個檔案名_merge.mp4`
- 用戶可在儲存對話框中自由修改
- 智能路徑設定到與輸入檔案相同目錄

### 🚀 EXE 獨立版本
- 無需安裝 Python 環境
- 一鍵啟動，包含所有必要工具
- 可複製到任何 Windows 電腦使用
- 完整中文檔名支援

### 🔧 中文檔名完美支援
- 自動處理編碼問題
- 使用臨時檔案技術避免字符衝突
- 支援任何中文、特殊字符檔名

## 🚀 快速開始

### 方式 1: EXE 版本（推薦）
1. 下載 `dist/影片合併工具.exe`
2. 雙擊啟動程式
3. 選擇工具開始合併

### 方式 2: Python 版本
1. 安裝工具：`python install_tools.py`
2. 啟動程式：`python video_merger_gui.py`
3. 選擇工具開始合併

### 步驟說明
程式會顯示兩個按鍵：
- **🔧 MP4-Merge**: 選擇多個 MP4 檔案進行無損合併
- **📼 VidMerger**: 選擇資料夾進行批量合併

## 📁 專案結構

```
Merge_video_from_github/
├── dist/                           # EXE 版本目錄
│   ├── 影片合併工具.exe            # 🎯 主程式 EXE 檔案
│   ├── 使用說明_EXE版本.txt        # EXE 版本說明
│   └── [其他支援檔案]
├── video_merger_gui.py             # Python GUI 主程式
├── mp4_merge_wrapper.py            # 中文檔名處理包裝器
├── install_tools.py                # 工具安裝腳本
├── build_exe.py                    # EXE 打包腳本
├── main.exe.bat                    # 快速啟動腳本
├── README.md                       # 專案說明
├── 使用說明.txt                    # 詳細使用說明
├── 中文檔名問題解決方案.md          # 技術解決方案
└── tools/                          # 工具目錄
    ├── mp4-merge/                  # MP4-Merge 工具
    │   └── mp4_merge-windows64.exe
    └── vidmerger/                  # VidMerger 包裝器
        ├── vidmerger.bat
        └── vidmerger_wrapper.py
```

## 📥 下載

### EXE 版本（推薦）
- 直接下載：`dist/影片合併工具.exe`
- 大小：約 11MB
- 無需安裝 Python 環境

### 完整專案
```bash
git clone https://github.com/JOVIANpega/Merge_video_from_github.git
cd Merge_video_from_github
```

## ⚙️ 系統需求

### EXE 版本
- **作業系統**: Windows 10/11 (64位元)
- **記憶體**: 建議 4GB 以上
- **磁碟空間**: 50MB 以上

### Python 版本
- **作業系統**: Windows (主要支援)
- **Python**: 3.6 或更高版本
- **FFmpeg**: VidMerger 需要 (可選，但建議安裝)

### FFmpeg 安裝
VidMerger 需要 FFmpeg 才能運作。請從 [FFmpeg 官網](https://ffmpeg.org/download.html) 下載並安裝。

## 🎯 使用場景

### 使用 MP4-Merge 當：
- ✅ 你有相同攝影機錄製的分段 MP4 檔案
- ✅ 想要無損合併（不重新編碼）
- ✅ 需要保留所有原始軌道和元數據
- ✅ 檔案格式和設定完全相同

### 使用 VidMerger 當：
- ✅ 你有不同格式的影片檔案
- ✅ 需要批量處理整個資料夾
- ✅ 影片的 FPS 不一致需要調整
- ✅ 想要自動生成章節標題
- ✅ 可以接受重新編碼

## 🔧 進階功能

### MP4-Merge 特色
- 拖放檔案支援
- 保留所有音訊和影片軌道
- 保留元數據
- 支援大於 4GB 的檔案

### VidMerger 特色
- 自動 FPS 調整
- 章節標題生成
- 支援多種影片格式
- 批量處理

## 🐛 故障排除

### 常見問題

1. **工具未找到**
   - 確保已執行 `install_tools.py`
   - 檢查 `tools/` 目錄是否存在

2. **VidMerger 無法運作**
   - 確保已安裝 FFmpeg
   - 檢查 FFmpeg 是否在系統 PATH 中

3. **MP4-Merge 合併失敗**
   - 確保所有檔案都是相同格式和設定
   - 檢查檔案是否損壞

## 📞 支援

如果遇到問題：
1. 檢查程式內的日誌輸出
2. 確認工具的原始 GitHub 頁面的說明
3. 檢查系統需求是否滿足

## 📈 版本歷史

### V1.0 "vierge mideo" (2025-08-03)
- ✅ 整合 MP4-Merge 和 VidMerger 工具
- ✅ 完整中文檔名支援
- ✅ 自動檔名生成功能
- ✅ EXE 獨立執行版本
- ✅ 圖形化使用者介面
- ✅ 完整錯誤處理和日誌系統

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

### 開發環境設置
```bash
git clone https://github.com/JOVIANpega/Merge_video_from_github.git
cd Merge_video_from_github
pip install -r requirements.txt
python install_tools.py
```

### 打包 EXE
```bash
python build_exe.py
```

## 📄 授權

本專案整合了開源工具，請參考各工具的原始授權：
- MP4-Merge: Apache-2.0, MIT
- VidMerger: 請參考原專案
- 本專案程式碼: MIT License

## 🙏 致謝

感謝以下開源專案：
- [gyroflow/mp4-merge](https://github.com/gyroflow/mp4-merge) - 無損 MP4 合併工具
- [tgotwig/vidmerger](https://github.com/tgotwig/vidmerger) - 多格式影片合併工具

---

🎉 **享受影片合併的樂趣！** 🎬✨

**⭐ 如果這個專案對您有幫助，請給個 Star！**
