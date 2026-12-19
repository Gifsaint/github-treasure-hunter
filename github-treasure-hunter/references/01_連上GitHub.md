# 01 連上 GitHub

目標：這台電腦裝好 git 和 GitHub 官方命令行工具 gh，並登錄用戶自己的 GitHub 賬號。

1. 查 git：`git --version`。
   - 沒有：macOS 運行 `xcode-select --install`，系統會彈窗，請用戶點「安裝」；Windows 運行 `winget install --id Git.Git -e`。
2. 查 gh：`gh --version`。
   - 沒有：macOS 有 Homebrew 就 `brew install gh`；沒有 Homebrew 就打開 https://cli.github.com ，下載官方安裝包讓用戶雙擊安裝；Windows 運行 `winget install --id GitHub.cli -e`。
3. 查登錄：`gh auth status`。
   - 沒登錄：運行 `gh auth login --hostname github.com --git-protocol https --web`。把屏幕上的一次性驗證碼念給用戶，瀏覽器會打開 github.com/login/device，請用戶自己輸入驗證碼、點「授權」。你不要替用戶點。
4. 查署名：`git config --global user.name`、`git config --global user.email`。沒有就問用戶要一個名字；郵箱可以用 GitHub 提供的隱私郵箱（在 GitHub 設置 → Emails 裡能看到 `……@users.noreply.github.com`）。
5. 彙報：「已經連上 GitHub，登錄的賬號是 ……」。

如果用戶還沒有 GitHub 賬號：請他打開 https://github.com/signup 免費註冊，按提示開好兩步驗證，註冊好再回來。
