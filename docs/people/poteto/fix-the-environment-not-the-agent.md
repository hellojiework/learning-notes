# 重複糾正時，改環境而不是再講一次

## 做法

- 發現自己一直為同一個錯誤糾正 agent 時，不要只在對話裡再提醒一次，而是修改塑造 agent 行為的環境。
- 從近期的提交、還原、審查意見、agent 說明檔，以及解釋權宜做法的註解中，找出反覆出現的錯誤，並依類型分組。同一類錯誤出現兩次才算一類。
- 每一類錯誤，從強制力最高、可行的層級開始修：
  1. 用架構排除：讓每份狀態只有一個擁有者、每件事只有一種支援的做法、刪掉 agent 可能照抄的舊做法和死碼。
  2. 用型別讓錯誤狀態寫不出來；如果錯誤的程式仍能編譯，就加 lint 或 CI 檢查，錯誤訊息要指出應該改用什麼。
  3. 用測試檢查行為。
  4. 文件或 agent 規則放最後，只留給需要判斷的情況，因為 agent 略過規則時不會有任何東西失敗。
- 每加一個新檢查，都要證明它會在一個真實發生過的錯誤上失敗。
- 在 agent 指令檔維護一張表，把每條規則和負責執行它的機制配對。規則存在卻沒有機制執行，代表同樣的錯誤還會再發生。
- 人工審查不在這份清單上。每次 PR 都要靠審查者抓同一個錯誤，正是這個做法要解決的問題。

## 為什麼

- 在對話裡糾正只對當下那一次有效。改掉環境，之後的 agent 就不會再犯。
- 可以把提交想像成快速生長的盆栽：與其放任它亂長，不如用適當的約束有意地引導方向。
- 假設每個 agent 只看得到它打開的檔案、會模仿最近的例子、會走最短的可行路徑，那麼從單一檔案看起來正確的修改，也應該對整個程式庫都正確。

## 適合什麼情況

- 同一個錯誤被糾正兩次以上時。
- 想讓缺乏背景資訊的 agent 也能一次做出高品質的 PR 時。
- 規則文件越來越多，但同樣的錯誤仍一再出現時。

## 原文連結

- [X 貼文：micromanaging vs correcting the environment](https://x.com/poteto/status/2106542593656111276)（A，2026-10-04）
- [X 貼文：糾正 agent 時叫它 shift left](https://x.com/poteto/status/2134680206749352047)（A，2026-12-20）
- [pstack /correct 技能](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)（A，讀取時版本 0.15.51）
- [pstack 指南 09：Fix the environment with /correct](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md)（A，讀取時版本 0.15.51）
- [pstack 原則：Encode Lessons in Structure](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md)（A，讀取時版本 0.15.51）
