# Permanent APK signing — v1.3 baseline

**Install the privately signed v1.3 APK once.** It uses `applicationId com.stockdropradar.app`, `versionCode 4`, and a dedicated RSA signing key (SHA-256 certificate `92a11eabd157abbd1098221493c0556c2608b8f8e7e474b0bb2b45856877e24d`).

Future builds **must** use the same key and a strictly higher `versionCode` to install without uninstalling or losing data.

## GitHub Actions setup — one-time only

The permanent private key is **not published**. This public repository contains only an encrypted copy at `signing/stockdropradar-key.p12.enc.b64`. The separate password must be added to the repository as an Actions secret, using the password file delivered privately with the original v1.3 signed APK.

1. Open [Actions repository secrets](https://github.com/Grimforsaken/StockDropRadarAndroid/settings/secrets/actions).
2. Create the secret named `RADAR_SIGNING_PASSWORD`.
3. Paste the private signing password and save.
4. Run [Build Stable Android Release](https://github.com/Grimforsaken/StockDropRadarAndroid/actions/workflows/build-stable-apk.yml).

With that secret present, the workflow decrypts the key, signs and verifies the APK, and publishes a GitHub Release. Without that secret, the workflow compiles an unsigned APK for local signing but **does not publish an updateable APK**.

**Do not use the Legacy Debug APK workflow:** it uses a different signing key and cannot upgrade the stable app. Never commit the password or the decrypted keystore to GitHub.

Keep a protected backup of the private `.p12` key and its password outside the repository. The signing identity is essential to preserving app updates.
