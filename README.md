# 中華民國萬萬稅：手機 App 專案

## 最簡單的做法：交給 Claude Code
1. 在電腦安裝 Claude Code，解壓縮這個資料夾。
2. 在這個資料夾打開 Claude Code，輸入：

   幫我把這個專案打包成 Android APK，照 CLAUDE.md 做，缺的工具也帶我裝好。

3. 完成後把 `app-debug.apk` 傳到 Android 手機安裝即可。

## 需要的工具（Claude Code 會幫你檢查）
- Node.js 24 以上
- Android Studio（內含 Android SDK 與 JDK）
- iPhone 版本需要 Mac 與 Xcode

## 說明
- App 為離線版，使用 2026-12-16 版內建稅制參數，不會自動檢查稅制更新。
- 稅制有變動時，請 Claude 重新產生 index.html，放進 `www/` 資料夾後再打包一次。
