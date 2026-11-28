#!/usr/bin/env python3
"""Build Sophie's Pug Parlor from src/game.html.

  index.html (+ sw.js, manifest)  the GitHub Pages site, installable as an app (PWA)
  dist/offline/                    play-offline download (open index.html in any browser)
  dist/desktop-app/                files the Windows desktop app (desktop/) loads

Run:  python3 build.py
"""
import base64, json, os, shutil, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(ROOT, "src", "game.html"), encoding="utf-8").read()
ASSETS = ["pugs", "fonts", "icons"]

def page(head_extra="", body_extra_before_script=""):
    i = SRC.index("</style>\n") + len("</style>\n")
    head, body = SRC[:i], SRC[i:]
    if body_extra_before_script:
        body = body.replace("<script>\n(function(){", body_extra_before_script + "\n<script>\n(function(){", 1)
    return ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
            "<meta name=\"description\" content=\"Sophie's Pug Parlor: a cozy click-and-serve game. Seat snorty pug guests, feed them, rub their bellies, and keep Sophie happy.\">\n"
            "<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}"
            "body{margin:0;font:14px system-ui,-apple-system,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>\n"
            + head_extra + head + "</head>\n<body>\n" + body + "</body>\n</html>\n")

def copy_assets(dest):
    for a in ASSETS:
        if os.path.isdir(os.path.join(dest, a)): shutil.rmtree(os.path.join(dest, a))
        shutil.copytree(os.path.join(ROOT, a), os.path.join(dest, a))

# 1. GitHub Pages site (PWA)
files = ["./", "index.html", "pug-sounds.wav", "manifest.webmanifest"] + [
    f"{a}/{f}" for a in ASSETS for f in sorted(os.listdir(os.path.join(ROOT, a))) if not f.endswith(".txt")]
version = hashlib.md5((SRC + "".join(files)).encode()).hexdigest()[:10]
pwa_head = ('<link rel="manifest" href="manifest.webmanifest">\n<meta name="theme-color" content="#7A4A9E">\n'
            '<link rel="icon" href="icons/icon-48.png" sizes="48x48">\n<link rel="apple-touch-icon" href="icons/icon-180.png">\n'
            '<script>if("serviceWorker" in navigator&&location.protocol==="https:")addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));</script>\n')
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page(pwa_head))
json.dump({
    "name": "Sophie's Pug Parlor", "short_name": "Pug Parlor", "id": "/pug-parlor/",
    "description": "A cozy click-and-serve game: seat snorty pug guests, feed them, rub their bellies, and keep Sophie happy.",
    "start_url": "./", "scope": "./", "display": "standalone", "orientation": "landscape",
    "background_color": "#2B1D31", "theme_color": "#7A4A9E", "categories": ["games", "entertainment"],
    "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
              {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
}, open(os.path.join(ROOT, "manifest.webmanifest"), "w"), indent=2)
open(os.path.join(ROOT, "sw.js"), "w").write(
    f"// Offline cache for Sophie's Pug Parlor (version {version})\n"
    f"const CACHE='pug-parlor-{version}';\nconst FILES={json.dumps(files)};\n"
    "self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));\n"
    "self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));\n"
    "self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});\n")

# 2 + 3. Offline download and desktop app files: everything local, sounds inlined for file:// pages
snd = base64.b64encode(open(os.path.join(ROOT, "pug-sounds.wav"), "rb").read()).decode()
for name in ("offline", "desktop-app"):
    d = os.path.join(ROOT, "dist", name); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
        page('<link rel="icon" href="icons/icon-48.png" sizes="48x48">\n', '<script src="pug-sounds.js"></script>'))
    open(os.path.join(d, "pug-sounds.js"), "w").write("window.PUG_SOUNDS_B64=\"" + snd + "\";\n")
    copy_assets(d)
    shutil.copy(os.path.join(ROOT, "CREDITS.txt"), d)
print("built: index.html, sw.js, manifest.webmanifest, dist/offline, dist/desktop-app")
