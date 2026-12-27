# 遭到 Filo 網站封鎖

瞭解為什麼 Filo 的網站或 API 會顯示「Access Denied」頁面，以及你可以怎麼做。

## 辨識封鎖 {#recognize}

Filo 使用 [Cloudflare](https://www.cloudflare.com) 保護網站和 API。如果 Cloudflare 封鎖你，你會看到標題為 **Access Denied**（拒絕存取）的頁面和 **403** 錯誤。封鎖涵蓋所有 Filo 網域，但不影響你 Discord 伺服器中的機器人。

## 為什麼會發生 {#causes}

| 遭到封鎖的對象 | 原因 |
| --- | --- |
| 你的 IP 位址 | 傳送了太多要求，或參與了攻擊。 |
| IP 範圍 | 同一個網路中有許多位址行為異常。 |
| 你的瀏覽器或應用程式 | 使用了無法辨識的 User-Agent。 |
| 你的網際網路供應商或國家／地區 | 有許多惡意要求來自該處。通常你會看到驗證碼，而不是遭到封鎖。 |

如果你與他人共用網路，例如學校、VPN 或行動數據，封鎖可能是其他人造成的。

## 先試試這些方法 {#try-first}

1. 等待一小時。自動封鎖是暫時的。
2. 關閉 VPN 或 Proxy。
3. 停用會變更 User-Agent 的擴充功能。
4. 嘗試其他網路，瞭解封鎖是與你的連線還是裝置有關。

## API 要求 {#api}

**429** 錯誤表示你傳送要求的速度太快。限制分為兩種：

- **個別限制** 適用於單一端點。如果超過限制，請等待後再呼叫。
- **全域限制** 適用於你的所有要求。在限制期間，你無法使用任何端點。

> [!WARN]
> 如果一小時內超過全域限制 5 次，你的 IP 位址會遭到封鎖 1 小時。收到 429 錯誤時，請停止傳送要求，並等待後再重試。

## 對永久封鎖提出申訴 {#appeal}

暫時封鎖會自動結束，無法申訴。如果某個位址持續造成問題，團隊可能會將封鎖改為永久。如果你遭到永久封鎖，請[送出申訴](https://filo.gg/appeal)。有些封鎖因其原因而無法解除。

## 驗證碼 {#captcha}

Filo 使用 [hCaptcha](https://www.hcaptcha.com) 區分真人和自動要求。使用時適用 hCaptcha 的[條款](https://www.hcaptcha.com/terms)和[隱私權政策](https://www.hcaptcha.com/privacy)。

[Filo Wiki 的 Cloudflare 說明（英文）](https://wiki.filobot.xyz/en/topics/cloudflare)
