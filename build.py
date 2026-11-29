#!/usr/bin/env python3
"""Build Sophie's Pug Parlor from src/game.html.

  index.html (+ sw.js, manifest)  the GitHub Pages site: sends visitors to the itch.io page
  dist/offline/                    play-offline download (open index.html in any browser)
  dist/desktop-app/                files the desktop apps (desktop/: Windows, macOS, Linux) load
  dist/mobile-app/                 files the phone and tablet apps (mobile/: Android, iOS) load
  dist/itch-demo/ (+ .zip)         free browser demo for itch.io: the first DEMO days, then "get the full game"

Run:  python3 build.py
"""
import base64, json, os, shutil

ITCH_URL = "https://feetballz.itch.io/sophies-pug-parlor"
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(ROOT, "src", "game.html"), encoding="utf-8").read()
ASSETS = ["pugs", "fonts", "icons"]

VIEWPORT = "width=device-width, initial-scale=1, viewport-fit=cover"

def page(head_extra="", body_extra_before_script="", viewport=VIEWPORT):
    i = SRC.index("</style>\n") + len("</style>\n")
    head, body = SRC[:i], SRC[i:]
    if body_extra_before_script:
        body = body.replace("<script>\n(function(){", body_extra_before_script + "\n<script>\n(function(){", 1)
    return ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            f"<meta name=\"viewport\" content=\"{viewport}\">\n"
            "<meta name=\"description\" content=\"Sophie's Pug Parlor: a cozy click-and-serve game. Seat snorty pug guests, feed them, rub their bellies, and keep Sophie happy.\">\n"
            "<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}"
            "body{margin:0;font:14px system-ui,-apple-system,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>\n"
            + head_extra + head + "</head>\n<body>\n" + body + "</body>\n</html>\n")

def copy_assets(dest):
    for a in ASSETS:
        if os.path.isdir(os.path.join(dest, a)): shutil.rmtree(os.path.join(dest, a))
        shutil.copytree(os.path.join(ROOT, a), os.path.join(dest, a))

# 1. GitHub Pages site: the game is sold on itch.io, so the page just sends visitors there.
#    The manifest stays so copies already installed as an app keep their name and icon.
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sophie's Pug Parlor</title>
<meta name="description" content="Sophie's Pug Parlor: a cozy click-and-serve game. Play the free demo or get the full game on itch.io.">
<link rel="canonical" href="{ITCH_URL}">
<meta http-equiv="refresh" content="0; url={ITCH_URL}">
<link rel="icon" href="icons/icon-48.png" sizes="48x48">
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;padding:24px;box-sizing:border-box;background:#2B1D31;color:#FFF9F4;
  font:16px system-ui,-apple-system,sans-serif;text-align:center}}
a{{display:inline-block;margin-top:8px;padding:12px 20px;border-radius:14px;background:#7A4A9E;color:#FFF9F4;font-weight:800;text-decoration:none;box-shadow:0 4px 0 #5C3479}}</style>
<script>location.replace({json.dumps(ITCH_URL)})</script>
</head>
<body>
<main>
<img src="icons/icon-192.png" width="96" height="96" alt="">
<h1>Sophie's Pug Parlor</h1>
<p>Sophie's Pug Parlor now lives on itch.io. Play the free demo in your browser or get the full game there.</p>
<a href="{ITCH_URL}">Go to itch.io</a>
</main>
</body>
</html>
""")
json.dump({
    "name": "Sophie's Pug Parlor", "short_name": "Pug Parlor", "id": "/pug-parlor/",
    "description": "A cozy click-and-serve game: seat snorty pug guests, feed them, rub their bellies, and keep Sophie happy.",
    "start_url": "./", "scope": "./", "display": "standalone", "orientation": "landscape",
    "background_color": "#2B1D31", "theme_color": "#7A4A9E", "categories": ["games", "entertainment"],
    "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
              {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
}, open(os.path.join(ROOT, "manifest.webmanifest"), "w"), indent=2)
# Browsers that installed the old site keep the full game in an offline cache. When they next check
# for updates they get this worker, which deletes that cache, removes itself and reloads open pages,
# so those copies land on the itch.io redirect too.
open(os.path.join(ROOT, "sw.js"), "w").write(
    "// Sophie's Pug Parlor moved to itch.io: clear the old offline copy of the game, then step aside.\n"
    "self.addEventListener('install',()=>self.skipWaiting());\n"
    "self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.map(k=>caches.delete(k))))\n"
    "  .then(()=>self.registration.unregister()).then(()=>self.clients.matchAll({type:'window'}))\n"
    "  .then(cs=>cs.forEach(c=>c.navigate(c.url)))));\n")

# 2 + 3. Offline download and desktop app files: everything local, sounds inlined for file:// pages
snd = base64.b64encode(open(os.path.join(ROOT, "pug-sounds.wav"), "rb").read()).decode()
for name in ("offline", "desktop-app"):
    d = os.path.join(ROOT, "dist", name); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
        page('<link rel="icon" href="icons/icon-48.png" sizes="48x48">\n', '<script src="pug-sounds.js"></script>'))
    open(os.path.join(d, "pug-sounds.js"), "w").write("window.PUG_SOUNDS_B64=\"" + snd + "\";\n")
    copy_assets(d)
    shutil.copy(os.path.join(ROOT, "CREDITS.txt"), d)

# 4. Phone and tablet apps: the app serves these files itself, so the sound loads as a plain file.
#    html.app makes the parlor fill the screen and moves the credits onto the title screen.
d = os.path.join(ROOT, "dist", "mobile-app"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
    page('<script>document.documentElement.classList.add("app")</script>\n',
         viewport=VIEWPORT + ", maximum-scale=1, user-scalable=no"))
shutil.copy(os.path.join(ROOT, "pug-sounds.wav"), d)
copy_assets(d)
shutil.copy(os.path.join(ROOT, "CREDITS.txt"), d)

# 5. Free browser demo for itch.io, played in the browser on the game's page. Update it with:
#      butler push dist/itch-demo feetballz/sophies-pug-parlor:html5 --userversion <version>-demo window.PUG_DEMO turns on demo mode in src/game.html
#    (day cap, locked difficulties, its own save). If you change "days", update DEMO_PITCH there too.
#    html.app makes the parlor fill itch's game frame and moves the credits onto the title screen.
DEMO = {"days": 2, "diffs": ["relaxed", "normal"], "url": ITCH_URL}
d = os.path.join(ROOT, "dist", "itch-demo")
if os.path.isdir(d): shutil.rmtree(d)
os.makedirs(d)
open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
    page('<script>document.documentElement.classList.add("app");window.PUG_DEMO=' + json.dumps(DEMO) + '</script>\n'
         '<link rel="icon" href="icons/icon-48.png" sizes="48x48">\n'))
shutil.copy(os.path.join(ROOT, "pug-sounds.wav"), d)
copy_assets(d)
shutil.copy(os.path.join(ROOT, "CREDITS.txt"), d)
shutil.make_archive(os.path.join(ROOT, "dist", "sophies-pug-parlor-demo"), "zip", d)
print("built: index.html, sw.js, manifest.webmanifest, dist/offline, dist/desktop-app, dist/mobile-app, "
      "dist/itch-demo (+ dist/sophies-pug-parlor-demo.zip)")
