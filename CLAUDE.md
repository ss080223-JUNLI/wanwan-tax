# 萬萬稅手機 App 專案說明（給 Claude Code）

這是把單一網頁計算器 `www/index.html` 包成 Android／iOS App 的 Capacitor 專案。
使用者不是工程師，請用繁體中文、白話溝通，並替他完成所有指令。

## 目標
產出可安裝的 Android APK（必要時也做 iOS）。

## 步驟
1. 檢查環境：`node -v` 需 ≥ 24；Android 需 JDK 21 與 Android SDK（裝 Android Studio 最簡單）。
   缺什麼就告訴使用者怎麼裝（Windows 可用 winget，Mac 可用 Homebrew），裝好再繼續。
   確認 `ANDROID_HOME`（或 `ANDROID_SDK_ROOT`）指到 SDK，且已接受授權（`sdkmanager --licenses`）。
2. `npm install`
3. `npm run setup:android`（建立 android 專案、用 assets/ 產生圖示與啟動畫面、同步網頁）
4. `npm run apk`（Windows 用 `cd android && gradlew.bat assembleDebug`）
5. 成品在 `android/app/build/outputs/apk/debug/app-debug.apk`，告訴使用者完整路徑，
   以及如何傳到手機安裝（需允許「安裝不明來源的應用程式」）。
6. iOS 只能在 Mac + Xcode：`npm run setup:ios` 後 `npx cap open ios`，在 Xcode 選手機執行；
   需 Apple ID 簽署，免費帳號 7 天需重簽。

## 注意
- 不要修改 `www/index.html` 的計算邏輯。它會自動偵測：沒有 Claude 環境時顯示「離線版」並使用內建稅制參數。
- 日後更新：把新的 index.html 換進 `www/`，執行 `npx cap sync` 再重新打包。
- 若要上架 Google Play，需正式簽署（`assembleRelease` + keystore），先詢問使用者。

## 每週稅制自動更新
- 內建稅制參數在 `www/index.html` 的 `const D={...}`，版本日在 `const BUILT='...'`。
- 查看目前參數：`python3 scripts/update_params.py --dump`
- 套用更新：把變動寫成 `{"key": 數值}` 的 JSON 檔，執行 `python3 scripts/update_params.py 檔案.json`；
  腳本會檢查參數名稱、拒絕變動超過一倍的數值，並把版本日改為當天。
- 每次檢查（不論有無變動）在 `TAX_UPDATES.md` 加一列紀錄；有變動才 commit 到 main，
  推上去後 GitHub Actions 會自動重新打包 APK 與 IPA。
- 稅率結構改變等無法用參數表示的變動，不要硬改程式，只記在 `TAX_UPDATES.md` 並提醒使用者。
