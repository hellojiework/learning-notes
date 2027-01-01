# 安全、身分與治理

本檔整理 Agent 攻擊面、提示注入、專案暴增後的身分與資安，以及企業代理平台上線前取捨的場次。

## Hacking the Ghost in the Agent

講者：陳仲寬

- 從 Agentic 系統的運作方式出發，整理整體攻擊面。
- 分析近期實際攻擊案例與漏洞趨勢。
- 以攻防演練中找到的實際漏洞，說明使用風險與對策。

簡報：未公開

共筆：[共筆](https://hackmd.io/4A4Q08EPTRypmGkClH8-MA)

## 兩年長出近 500 個 AI 專案，我們如何守住身分、品質與資安

講者：Bo Yi Wu

- 內部 AI 專案數量與形式快速增加，形式包含 Web 服務、命令列工具與 MCP Server；只要碰到公司資源，就要處理登入、授權與認證。
- 各專案各自做認證、長期金鑰外流，以及 Agent 數量超過人員之後，靠提醒自律已難以守住。
- 分享以可撤銷身分、能力接入邊界，以及程式審查把關這三條規則，處理身分、品質與資安。

簡報：[簡報連結](https://speakerdeck.com/appleboy/liang-nian-chang-chu-jin-500-ge-ai-zhuan-an)

共筆：[共筆](https://hackmd.io/IZJBVIMuSY-icl-jt-nYMA)

## 資料？指令？ Agent 傻傻分不清楚

講者：Fngi 徐方繹

- API 回應、網頁與工具輸出，現在也會被 Agent 讀取；Agent 可能分不清哪些是資料、哪些是指令。
- 若惡意文字被寫進 Agent 會讀到的內容，它可能外送機密或執行非預期操作。
- 議程主張不要只要求模型自己分辨惡意提示，而要把連線對象、寄送對象與下一步動作放到模型外，用程式判斷。

簡報：[簡報連結](https://drive.google.com/file/d/1oilar47h-LlY5BuVKOtaRd9KcWxiSuGj/view?usp=sharing)

共筆：[共筆](https://hackmd.io/tYMG11V4RFWftoH8LLtuEA)

## 讓 AI Agent 上線之前：企業AI 代理平台的設計與取捨

講者：黃冠中

- Agent 進入企業場景後，問題不只是能做什麼，還包括能存取哪些資料、哪些操作需要人同意，以及出錯時能否停下並追查。
- 分享建構企業 Agent 平台的經驗：把權限管理、執行控管與紀錄追溯做進平台。
- 並拆解達成這些需求所需的技術細節與設計取捨，供開發與產品規劃時檢查上線準備。

簡報：未公開

共筆：[共筆](https://hackmd.io/ioolPZh6RkCMYsQgsOssKg)
