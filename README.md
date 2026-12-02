# Stock Drop Radar for Android

Android app for watchlist monitoring, stock-drop alerts, charts, related company headlines and optional 15-minute background checks.

## Install and update

Use the **permanently signed release APK**, not the automatic debug APK. After installing the signed v1.3 baseline, later APKs signed with the **same key** and a **higher versionCode** can install over it while preserving local app data. Earlier v1.1/v1.2 debug APKs cannot be upgraded in place to this differently signed baseline.

Stable signed releases: https://github.com/Grimforsaken/StockDropRadarAndroid/releases

## Build workflows

- `Build Stable Android Release` compiles a release APK and signs it when the GitHub Actions repository secret `RADAR_SIGNING_PASSWORD` is present and correct. Successful signing publishes the signed `v1.3.0-stable` release.
- `Build Android APK` builds a **debug** APK for testing. Do **not** distribute or install debug builds over the stable signed app; debug signing keys can change.

The encrypted PKCS#12 signing key is in `signing/stockdropradar-key.p12.enc.b64`. Its decryption password must be stored as a GitHub Actions repository secret and backed up privately, **not** committed or posted in issues. Keep an offline backup of the signing key and password; losing them prevents future compatible updates.

## Limitations

Stock prices use unofficial Yahoo Finance data and news uses Google News RSS. Prices may be delayed or unavailable. Android background checks via WorkManager are best effort; battery management and connectivity can delay 15-minute checks. The app does not place trades.
