# rFakeDataFromCsv

Windows 命令列小工具，用來模擬設備資料：從 CSV 讀取測試資料，每隔固定秒數用 HTTP PUT 送到 node-object 伺服器。沒有真實設備時，可用來測試儀表板、告警與後端。

原始程式由 Julian 撰寫，後續由 James 修改。

## 特色

- 兩種取值方式：依欄位順序輪播，或每次隨機挑選
- 每一輪把所有 uid 的值整批送出
- 支援 HTTP／HTTPS，port 後面可加路徑
- 連線失敗、逾時（10 秒）或伺服器回傳非 JSON 時不會中斷，下一輪繼續
- 按 **Q** 結束

## 快速開始

1. 從 [Releases](https://github.com/jamesldswang/rFakeDataFromCsv/releases) 下載 zip 並解壓縮。
2. 把 `config.example.csv` 複製成 `config.csv`，填入伺服器位址與 Token。
3. 把 `FD.example.csv` 複製成 `FD.csv`，換成你的測試資料。
4. 三個檔案放在同一個資料夾，執行 `rFakeDataFromCsv3_5.exe`。

設定與資料格式見 [USER_GUIDE.md](USER_GUIDE.md)。

### 用 Python 執行

```
pip install -r requirements.txt
python rFakeDataFromCsv3_5.py
```

### 打包 exe

```
pip install pyinstaller
python -m PyInstaller --onefile --console rFakeDataFromCsv3_5.py
```

產物在 `dist\rFakeDataFromCsv3_5.exe`。v3.5.1 以 Python 3.14 打包。

## 檔案說明

| 檔案 | 用途 |
|---|---|
| `rFakeDataFromCsv3_5.py` | 主程式 |
| `config.example.csv` | 連線設定範本 |
| `FD.example.csv` | 測試資料範本 |
| `config.csv`、`FD.csv` | 實際設定與資料，不納入 git |
| `USER_GUIDE.md` | 使用手冊 |
| `CHANGELOG.md` | 更新紀錄 |
| `SKILL.md` | 給 Claude Code 的維護說明 |

## 注意事項

- `config.csv` 內含明碼 Token，不要上傳或分享。
- 程式不驗證 HTTPS 憑證（`verify=False`），請只在信任的網路使用。
- Q 鍵是全域監聽：在其他視窗打字按到 q，也會結束程式。
