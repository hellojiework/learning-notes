# AI Coding 與 Agent 開發

本檔整理以 AI 寫程式、自製 harness、Agent 串接，以及前端如何呈現 Agent 過程為主的場次。

## 從 AI Coding 到 Agentic Coding 的阻礙與成果

講者：Justin 蕭晊莛

- 分享把重點放在導入後是否達到預期、交付有沒有加快，以及團隊與既有程式是否準備好新的開發模式。
- 從輔助寫程式走到 Agent 自主執行時，阻力常出現在需求定義、品質驗證、平台信任，以及人的角色如何被重新理解。
- 場次討論人與 Agent 如何分工，以及 Agent 上線前團隊需要先補齊的基礎。

簡報：[簡報連結](https://speakerdeck.com/neokn/ai-coding-agentic-coding)

共筆：[共筆](https://hackmd.io/HmjH0Vg_SRyimb4wL7g7Zw)

## AI 時代下工程師的生存之道

講者：奶綠茶

- 議程從實戰出發，討論 AI 已能寫程式之後，工程師仍要處理的判斷、問題拆解與品質把關。
- 分享把 AI 從工具轉成可一起工作的對象時，工程師需要承擔的驗證責任。
- 聽眾可帶走的問題是：在這個階段，工程師下一步該追求什麼。

簡報：[簡報連結](https://docs.google.com/presentation/d/1sqi4cpqJL7jgpPEDrBGmUEqdI6RVPJx1_gYVJgdG_hQ/edit?usp=sharing)

共筆：[共筆](https://hackmd.io/EvkDFVkxTBaSgAoY4fw06Q)

## 頁問背後的秘密：自製 harness 的心得分享

講者：Will 保哥

- 介紹一套可在瀏覽器運行的 coding agent：它要理解網頁脈絡，並協助完成任務，而不是單純爬蟲或自動化腳本。
- 內容涵蓋 harness 設計、讓模型理解頁面與操作 DOM、任務規劃與執行，以及實作中的取捨。
- 共筆補充：模型以外的工具、快照、風險分級與治理，被放在 harness 這一層處理。

簡報：未公開

共筆：[共筆](https://hackmd.io/_J8emfOVRuuTcNn134IFjg)

## 我不會寫 Code，但我有一整個 AI 開發團隊

講者：Leo Liao 廖鴻林

- 議程提問：不會寫程式的人，能否帶著 AI 把想法做成產品。
- 挑戰被放在說清楚需求、讓 AI 理解專案背景，以及確認成果符合期待。
- 流程從需求討論、使用者故事、系統設計，接到實作與驗證；人仍要定義問題、拆任務、訂驗收並做關鍵決定。

簡報：未公開

共筆：[共筆](https://hackmd.io/_dNIBY9JSUC12LHN6DB-QA)

## Code 不用你寫了，然後呢？Agent 很新，問題很老

講者：陳正瑋（艦長）

- 場次把今日導入 Agent 的討論，對照十多年前 DevOps 從追工具、追名詞，再回到人、系統與流程的過程。
- 沿著交付流程，從需求走到導入，檢視系統、流程與人三層裡常見的正反說法。
- 議程追問：寫程式變快之後，交付為何不一定變快，以及軟體工廠這類想像的終點在哪裡。

簡報：[簡報連結](https://speakerdeck.com/cheng_wei_chen/code-bu-yong-ni-xie-liao-ran-hou-ni-agent-hen-xin-wen-ti-hen-lao-gong-kai-ban)

共筆：[共筆](https://hackmd.io/fiQGsqE2SEi0zwtSCMwsBA)

## agent first 的 web 開發心得

講者：TonyQ

- 分享這一年幾乎只用 AI Agent 做網站開發與系統維護的觀察。
- 內容涵蓋前端、後端、App、CLI 與維運場景，以及人要介入到什麼程度。
- 議程希望聽眾思考 AI 可用的面向與場景，而不只停留在單一工具操作。

簡報：[簡報連結](https://slides.com/tonyq/agent-first-web)

共筆：[共筆](https://hackmd.io/glI0N080RzGY_uL6njgQZw)

## 從畫資料到畫過程：Agentic AI 如何改寫前端

講者：Summer Tang

- 以實際產品為例，討論如何讓使用者看得見、管得住、信得過 Agent 的執行過程。
- 前端工作從呈現一筆結果，轉成呈現一連串事件與狀態。
- 議程也談到多人與 Agent 協作時的任務接力、記憶掌控，以及讓網站先被 AI 讀懂。

簡報：[簡報連結](https://www.cythilya.tw/2026/12/12/how-agentic-ai-rewrites-frontend/)

共筆：[共筆](https://hackmd.io/PYg_V5isRLakAYx6q3wOxw)

## 透過 WebMCP 打造 Agent-Ready 的現代網站

講者：Kuro Hsu

- 議程指出，靠截圖或解析 DOM 的瀏覽器 Agent 容易因改版失效，網站需要變成人和 Agent 共用的結構化介面。
- 介紹以 WebMCP 把頁面既有功能與狀態提供給 Agent，並示範與現代前端框架整合時的實作細節。
- 網站對 Agent 開放後，還要處理提示注入、工具投毒與前端資安邊界。

簡報：[簡報連結](https://webconf-2026-webmcp.vercel.app/)

共筆：[共筆](https://hackmd.io/_XALo9K4Rrqt9Q3-T5r17A)

## AI 都會寫程式了，前端還剩下什麼? 從串接 Agent 看前端的新戰場

講者：PJCHENder 陳柏融

- 從開發 AI 助理產品的經驗出發，說明 Agent 開始替使用者完成操作後，前後端契約如何改變。
- 討論為何改用串流、如何呈現思考與工具呼叫事件、如何讓 Agent 知道使用者正在看的頁面，以及需要確認時如何做人工介入。
- 議程把前端在 AI 時代的工作，放在狀態、協定與互動設計，而不只是產生元件。

簡報：[簡報連結](https://pjchender.dev/blog/webconf-2026-frontend-agent/)

共筆：[共筆](https://hackmd.io/skWnpXILT3201qLNHUaezg)
