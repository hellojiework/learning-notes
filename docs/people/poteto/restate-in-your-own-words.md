# 動手前先讓 agent 用自己的話複述

## 做法

- 交代任務後、agent 開始執行前，請它用自己的話重述它認為的目標，以及要解決的問題。
- 遇到雜亂的需求，例如很長的討論串或描述模糊的 bug，把複述當成第一步，並要求先不要改任何程式。
- 對照複述和原本的意思。如果理解有偏差，在這個階段修正。
- 一開始先不要說出自己對原因的猜測。先讓 agent 重述問題，再分享推測。
- 用語音或不整理的方式一次講很多背景時，送出前也可以請 agent 用自己的話複述，確認它理解正確。

## 為什麼

- agent 出錯常見的原因之一，是誤解了使用者要的東西。複述能在還沒有任何程式產生之前，就把誤解顯露出來。
- 在複述階段修正，只需要一則訊息；等到做錯了才發現，就要重做一次修改。
- 先說出自己對原因的猜測，會讓 agent 只往被指向的方向找。

## 適合什麼情況

- 需求很長、很亂，或一次包含好幾件事時。
- 用語音輸入、內容沒有事先整理時。
- 要把一件工作交給 agent 規劃或自動化，開始執行之前。
- 不確定 agent 是否理解任務時。

## 原文連結

- [X 貼文：restate in your own words](https://x.com/poteto/status/2104744961904394699)（A，2026-09-29）
- [X 貼文：/in-your-own-words 成為 pstack 技能](https://x.com/poteto/status/2110047236369547621)（A，2026-10-13）
- [pstack 指南 02：What goes in a prompt](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/02-poteto-mode.md)（A，讀取時版本 0.15.51）
- [X 貼文：Grok Bot 使用指南，最後請 bot 用自己的話複述](https://x.com/poteto/status/2116576229319233596)（A，2026-11-01）
- [X 文章：Automate Anything with Grok Bot](https://x.com/poteto/status/2123159537016533493)（A，2026-11-19）
