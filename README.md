# GitHub 尋寶獵人 AI Skill

給普通人的 GitHub 三件神器，一個命令都不用背：

- **藏寶圖**：每天一早，AI 替你把 GitHub 上最新、最炸裂的開源項目篩好、講成大白話；看中哪個，一句話在你電腦的「試驗田」裡跑起來；真好用，收進你的 AI 工具箱。
- **時間門**：給任何一個資料夾裝上 Git 存檔。AI 改壞了、想回到昨天那一版、想看今天到底改了什麼，一句話就行。
- **任意門**：一個 GitHub 私有倉庫，把你的每一台電腦、手機和不同的 AI 智能體接到同一張桌子上接力幹活。

## 怎麼裝（最簡單）

複製這個倉庫的網址，丟給你的 Codex（或 Claude Code），說一句：

> 幫我裝上這個技能：https://github.com/Gifsaint/github-treasure-hunter

裝好後新開一個對話，說「幫我開始」。

## 手動安裝

- **Codex**：把 `github-treasure-hunter/` 整個資料夾放進 `~/.codex/skills/`（或用內建的 `$skill-installer`，路徑填 `github-treasure-hunter`）。
- **Claude Code**：把 `github-treasure-hunter/` 放進 `~/.claude/skills/`。

## 你可以這樣說

| 你說 | 它做 |
|---|---|
| 幫我連上 GitHub | 裝好 git 和 GitHub 官方命令行工具，帶你在瀏覽器裡授權 |
| 幫我找處理 PDF 最好用的開源工具，一萬顆星以上 | 搜索、體檢、三句話推薦 |
| 每天早上七點幫我盯 GitHub 新項目 | 建每日尋寶雷達定時任務，日報寫進你的資料夾 |
| 這個鏈接拿來試試 | 在 `~/GitHub試驗田/` 裡下載、讀說明書、安裝、跑一遍 |
| 把剛才的流程做成技能 | 封裝成你自己的技能 |
| 給這個資料夾裝時間門 / 回到昨天那一版 | Git 存檔、讀檔、紅綠對比 |
| 推到 GitHub 私有倉庫 | 建私有倉庫、推送、另一台電腦拉取 |

## 安全

陌生項目只在試驗田跑；密碼和密鑰不交給陌生項目；安裝包只認項目自己的 Releases；定時任務不開「完全訪問」。完整清單見 `github-treasure-hunter/references/08_安全清單.md`。

## 需要

- 一個免費 GitHub 帳號
- macOS 或 Windows，裝有 ChatGPT 桌面端的 Codex 或 Claude Code
- Python 3（尋寶雷達腳本只用標準庫）

---

YouTube：令狐AI複利實驗室 · MIT License
