from pathlib import Path
p = Path("app/build.gradle")
text = p.read_text()
old = "versionCode 3\n        versionName '1.2.0-android'"
assert text.count(old)==1, "Expected v1.2 source"
p.write_text(text.replace(old, "versionCode 4\n        versionName '1.3.0-android'"))
print("Version 1.3.0 baseline: versionCode 4")
