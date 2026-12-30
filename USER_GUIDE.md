# 使用手冊

## 1. 準備檔案

把 `rFakeDataFromCsv3_5.exe`、`config.csv`、`FD.csv` 放在同一個資料夾，並從該資料夾執行。`config.csv` 與 `FD.csv` 可由 `.example.csv` 範本複製而來。

## 2. config.csv

只使用 A 欄，共 4 列：

| 列 | 內容 | 範例 |
|---|---|---|
| 1 | 伺服器位址，要含 `http://` 或 `https://` | `http://192.168.1.10` |
| 2 | port，後面可加路徑 | `9330` 或 `5443/node-object/` |
| 3 | 取值方式：`1` 依欄位輪播，`0` 隨機 | `1` |
| 4 | node-object 的存取 Token | `YOUR_TOKEN_HERE` |

## 3. FD.csv

| 列 | 內容 |
|---|---|
| 1 | A 欄填間隔秒數，例如 `5` |
| 2 | 標題列，只用來計算資料有幾欄，**不會送出** |
| 3 以後 | 資料：A 欄備註、B 欄 uid、C 欄以後是值 |

範例：

```
5,,,,
name,uid,1,2,3
範例數值,DEMO@device001@value,10,20,30
範例告警,DEMO@device001@alarm,0,1,0
```

- 輪播模式：第 1 輪送 C 欄、第 2 輪送 D 欄……送完最後一欄再從 C 欄開始。
- 隨機模式：每個 uid 各自從自己的值中隨機挑一個。
- 每一列的欄數要和第 2 列相同，不要留空白列，否則程式會出錯停止。
- 值一律以字串送出（`"10"`）。
- 跑完一輪的時間＝欄數 × 間隔秒數。

請存成 UTF-8 編碼的 CSV。

## 4. 執行與結束

執行後，每一輪會顯示送出的資料、HTTP 狀態碼與伺服器回應。按 **Q** 結束。

Q 鍵是全域監聽，在其他視窗打字按到 q 也會結束程式。

## 5. 常見問題

| 畫面訊息 | 原因與處理 |
|---|---|
| `API request failed: ...` | 連不上或逾時。檢查位址、port 與網路；程式會在下一輪繼續，失敗的那一欄不會補送 |
| `API status: 401` 或 `403` | 通常是 Token 錯誤或沒有權限 |
| `API response (not JSON): ...` | 伺服器回傳的不是 JSON，常見於路徑錯誤或閘道錯誤 |
| `FileNotFoundError` | 資料夾裡缺少 `config.csv` 或 `FD.csv` |
| `IndexError` | CSV 有空白列，或某列欄數比第 2 列少 |
| `InsecureRequestWarning` | 使用 HTTPS 時的正常警告，因為程式不驗證憑證 |
