from pathlib import Path
root = Path(__file__).resolve().parent

def patch(file, before, after):
    p = root / file
    data = p.read_text()
    if data.count(before) != 1:
        raise RuntimeError(f"Expected exactly one match in {file}")
    p.write_text(data.replace(before, after))

patch(Path('app/build.gradle'), "versionCode 2\n        versionName '1.1.0-android'", "versionCode 3\n        versionName '1.2.0-android'")
patch(Path('app/src/main/java/com/stockdropradar/app/RadarScheduler.java'), '''int minutes = new RadarStore(context).settings().optInt("refreshMinutes", 30);
        minutes = Math.min(240, Math.max(15, minutes));''', '''org.json.JSONObject settings = new RadarStore(context).settings();
        // Fast monitoring overrides the regular interval; otherwise use at least 30 minutes.
        int minutes = settings.optBoolean("fastChecksEnabled", false)
            ? 15 : Math.min(240, Math.max(30, settings.optInt("refreshMinutes", 30)));''')
patch(Path('app/src/main/java/com/stockdropradar/app/RadarStore.java'), '''s.put("refreshMinutes", 30); s.put("scanEnabled", true);''', '''s.put("refreshMinutes", 30); s.put("fastChecksEnabled", false);
            s.put("scanEnabled", true);''')
patch(Path('app/src/main/java/com/stockdropradar/app/RadarStore.java'), '''public String saveSettings(String raw) {''', '''/** Toggle 15-minute background checks immediately, independently of other unsaved settings. */
    public void setFastChecksEnabled(boolean enabled) {
        synchronized (LOCK) {
            JSONObject s = settings();
            try { s.put("fastChecksEnabled", enabled); put("settings", s); }
            catch (JSONException ignored) {}
        }
    }
    public String saveSettings(String raw) {''')
patch(Path('app/src/main/java/com/stockdropradar/app/RadarStore.java'), '''if (mins < 15 || mins > 240) return "Interval must be between 15 and 240 minutes.";''', '''if (mins < 30 || mins > 240) return "Standard interval must be between 30 and 240 minutes.";''')
patch(Path('app/src/main/java/com/stockdropradar/app/RadarStore.java'), '''s.put("refreshMinutes", mins);
                s.put("scanEnabled", incoming.getBoolean("scanEnabled"));''', '''s.put("refreshMinutes", mins);
                s.put("fastChecksEnabled", incoming.getBoolean("fastChecksEnabled"));
                s.put("scanEnabled", incoming.getBoolean("scanEnabled"));''')
patch(Path('app/src/main/java/com/stockdropradar/app/MainActivity.java'), '''@JavascriptInterface public void checkNow() { RadarScheduler.checkNow(MainActivity.this); }''', '''@JavascriptInterface public void setFastChecksEnabled(boolean enabled) {
            store.setFastChecksEnabled(enabled);
            ui.post(() -> RadarScheduler.schedule(MainActivity.this));
        }
        @JavascriptInterface public void checkNow() { RadarScheduler.checkNow(MainActivity.this); }''')
html = Path('app/src/main/assets/index.html')
patch(html, '''<option value="15">15 minutes</option><option value="30">30 minutes</option>''', '''<option value="30">30 minutes</option>''')
patch(html, '''<div class="settings-card"><h3>Monitoring</h3>
      <div class="settingrow"><div><label for="scanEnabled">Rotating market scanner''', '''<div class="settings-card"><h3>Monitoring</h3>
      <div class="settingrow"><div><label for="fastChecksEnabled">Check every 15 minutes</label><small>Switch on for automatic 15-minute background checks. Switch off to use the normal interval above. Saves immediately. Android may delay checks to save battery.</small></div><input class="switch" id="fastChecksEnabled" type="checkbox" onchange="toggleFastChecks()" /></div>
      <div class="settingrow"><div><label for="scanEnabled">Rotating market scanner''')
patch(html, "' · checks every '+s.refreshMinutes+' minutes (best effort)'", "' · checks every '+(s.fastChecksEnabled?'15':Math.max(30,s.refreshMinutes||30))+' minutes (best effort)'")
patch(html, '''function loadSettings(){if(!state)return;const s=state.settings; $('dayThreshold').value=s.dayThreshold; $('fiveDayThreshold').value=s.fiveDayThreshold; $('refreshMinutes').value=s.refreshMinutes; $('scanEnabled').checked=s.scanEnabled;''', '''function toggleFastChecks(){if(!bridge())return;const enabled=$('fastChecksEnabled').checked; window.Radar.setFastChecksEnabled(enabled); if(state && state.settings) state.settings.fastChecksEnabled=enabled; $('refreshMinutes').disabled=enabled;renderHeader();}
function loadSettings(){if(!state)return;const s=state.settings; $('dayThreshold').value=s.dayThreshold; $('fiveDayThreshold').value=s.fiveDayThreshold; $('refreshMinutes').value=Math.max(30,s.refreshMinutes||30); $('fastChecksEnabled').checked=!!s.fastChecksEnabled; $('refreshMinutes').disabled=!!s.fastChecksEnabled; $('scanEnabled').checked=s.scanEnabled;''')
patch(html, '''refreshMinutes:Number($('refreshMinutes').value),scanEnabled:''', '''refreshMinutes:Number($('refreshMinutes').value),fastChecksEnabled:$('fastChecksEnabled').checked,scanEnabled:''')
readme = root / 'README.md'
readme.write_text(readme.read_text() + """
## v1.2: One-tap 15-minute background monitoring

In Settings > Monitoring, switch **Check every 15 minutes** on to schedule 15-minute checks immediately; switch it off to return to the standard interval (30 to 240 minutes). Saving other settings is not required for the fast-check toggle. The scanner and notification switches remain independent. Android's WorkManager may delay individual checks due to network availability, Doze or battery optimizations.
""")
print("Applied 15-minute switch update")
