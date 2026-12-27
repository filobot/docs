# 新聞頻道

在伺服器的頻道中接收 Filo 公告、服務狀態、免費遊戲和其他新聞。

## 追蹤來源 {#follow}

你和 Filo 都需要文字頻道的 **管理 Webhook** 權限。接著選擇來源和頻道。如果沒有填寫頻道，Filo 會使用你執行指令的頻道。

```discord
/news follow news: Free Games channel: #免費遊戲
```

Filo 會將要求排入佇列，並在片刻後加入頻道。之後 Discord 會透過 **追蹤** 功能，在該頻道發布每則新貼文。一個頻道最多可以有 10 個 Webhook。如果 Filo 表示數量過多，請刪除不再使用的 Webhook。

## 來源 {#sources}

| 來源 | 發布內容 |
| --- | --- |
| Filo's Announcements | 服務變更、特別活動和其他重要訊息 |
| Filo's Status Reports | 服務中斷和預定維護 |
| Filo's Developer Updates | Filo 及其服務的近期變更 |
| Free Games | 限時免費的遊戲 |
| MyAnimeList Feed | 動畫和漫畫新聞 |
| Discord datamining | 在 Discord 應用程式中發現的變更 |

追蹤來源之前，可以執行 `/news info` 瞭解它的內容。

## 停止追蹤 {#stop}

在 Discord 中開啟頻道設定，選擇 **整合 → 已追蹤的頻道**。選擇來源並取消追蹤。

> 你也可以在 [status.filo.gg](https://status.filo.gg) 查看 Filo 目前的狀態。
