# 成員和訊息檢舉

讓成員檢舉訊息或其他成員，交由你的管理團隊審查。

## 選擇成員可以檢舉的對象 {#types}

在 `/setup` 中開啟 **Community modules → Reports**（社群模組 → 檢舉）。成員檢舉和訊息檢舉有各自的設定。選擇你想設定的類型。

## 設定目標頻道 {#destination}

選擇一個管理團隊可以閱讀的私人頻道。Filo 在該頻道需要 **檢視頻道**、**發送訊息**、**嵌入連結** 和 **讀取訊息歷史** 權限。請為每種檢舉設定各自的目標頻道，並與審核日誌分開。

啟用所選的檢舉類型。你也可以在設定中選擇要通知哪些身分組，以及檢舉必須附上多少證據。

## 調整規則 {#rules}

| 設定 | 變更的內容 |
| --- | --- |
| 通知身分組 | 每次檢舉時 Filo 會提及的身分組，最多 5 個 |
| 忽略身分組 | 擁有該身分組的成員無法送出檢舉 |
| 證據 | 檢舉必須附上的連結數量，0 到 5 個 |
| 原因長度 | 成員和審查者填寫原因的最短與最長字數 |
| 私人訊息 | 檢舉人是否會得知結果 |
| 已審查的檢舉 | 審查完成後，Filo 是否會刪除檢舉 |
| 例外 | 最多 25 個無法檢舉的頻道或身分組 |

> [!TIP]
> 如果收到許多沒有證據的檢舉，請要求至少附上一個連結。Filo 接受 Imgur、Gyazo、YouTube 的連結，以及上傳到 Discord 的檔案連結。

## 送出檢舉 {#submit}

在 Discord 中開啟成員或訊息的右鍵選單。在 **應用程式** 中選擇 Filo 的檢舉動作，並依照指示操作。確認檢舉已送達該類型設定的頻道。

你也可以使用指令檢舉成員：

```discord
/report member member: @Zed reason: 透過私人訊息傳送詐騙內容
```

成員必須間隔 60 秒才能再次檢舉。他們無法檢舉自己、機器人、伺服器擁有者，或具有 **管理員** 或 **管理伺服器** 權限的成員。

## 審查檢舉 {#review}

每則檢舉都會附上詳細資料和處理用的按鈕。

```discord-message
channel: 檢舉
messages:
  - text: <@&管理團隊>
    embed:
      color: yellow
      title: Report log
      fields:
        - name: Event triggered
          value: Reported Member.
        - name: Status
          value: Pending.
        - name: Member
          value: "**[Zed](#)** (123456789012345678)"
        - name: Case ID
          value: "#4"
          inline: true
        - name: Date
          value: 2026/12/26 @ 10:24 (幾秒前)
          inline: true
        - name: Responsible
          value: "**[User](#)** (234567890123456789)"
        - name: Reason
          value: 透過私人訊息傳送詐騙內容
      server: Night Owls
      date: 今天 10:24
    buttons:
      - label: Approve
        style: success
      - label: Deny
        style: danger
      - label: Ignore
      - label: Miscellaneous actions
        style: primary
```

| 按鈕 | 功能 |
| --- | --- |
| Approve（核准） | 接受檢舉，並要求你填寫原因。 |
| Deny（拒絕） | 駁回檢舉，並要求你填寫原因。 |
| Ignore（忽略） | 將忽略身分組給予檢舉人，使其無法再送出檢舉。再次選擇即可移除身分組。檢舉會維持未處理狀態。 |
| Miscellaneous actions（其他動作） | 開啟成員的頭像或個人檔案。 |
| Manage this message（管理此訊息） | 開啟可對訊息執行的動作。只會出現在訊息檢舉中。 |

若要使用 **Ignore**，請先為成員檢舉[選擇忽略身分組](#rules)。核准檢舉不會處分任何人。請使用[處分指令](sanctions.md)決定下一步。

若要審查檢舉，團隊成員需要 Discord 的 **管理身分組** 權限，或以下其中一項 Filo 權限：**APPROVE_REPORTS**、**DENY_REPORTS** 或 **MANAGE_REPORTS**。[指派 Filo 權限](../reference/filo-permissions.md)

[Filo Wiki 的檢舉（英文）](https://wiki.filobot.xyz/en/modules/reports)
