# Stock Drop Radar for Android

This repository builds an Android APK for **Stock Drop Radar** using GitHub Actions. It monitors selected stocks for configured percentage drops, shows recent price charts and relevant company headlines, and can schedule background checks.

**Install:** open the **Actions** tab, select the latest successful **Build Android APK** run, download the `StockDropRadar-debug-apk` artifact, extract `app-debug.apk`, and install it on Android. This debug APK is intended for personal testing, not Play Store distribution.

The app uses unofficial Yahoo Finance data and Google News RSS. Prices may be delayed or unavailable, and Android background checks are best-effort rather than instant. This app does not trade stocks.

The source project is provided in the `android-source.tar.xz.b64` archive and automatically unpacked by the GitHub Actions workflow before building.
