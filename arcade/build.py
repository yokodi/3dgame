"""Builds the camera-free Devin Arcade version into arcade/dist and arcade/game.zip."""
import pathlib, shutil, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
here = root / "arcade"
dist = here / "dist"
shutil.rmtree(dist, ignore_errors=True)
dist.mkdir()

s = (root / "index.html").read_text()
def rep(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b)

rep('<meta name="viewport" content="width=device-width, initial-scale=1">',
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">')
rep('<link rel="preconnect" href="https://fonts.googleapis.com">\n', "")
rep('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n', "")
rep('<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600&display=swap" rel="stylesheet">',
    '<link href="fonts/fredoka.css" rel="stylesheet">')
rep('"three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",\n  "mediapipe": "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/vision_bundle.mjs"',
    '"three": "./three.module.min.js"')
rep('<body>\n', '<body>\n<div id="arcLoad" style="position:fixed;inset:0;z-index:50;display:grid;place-items:center;background:linear-gradient(#dfe9f3,#f4f7fb);font:600 22px system-ui,sans-serif;color:#40506a"><div style="text-align:center">Tornázz velem!<div style="margin:14px auto 0;width:180px;height:10px;border-radius:9px;background:#fff;overflow:hidden"><i style="display:block;height:100%;width:40%;border-radius:9px;background:#ff8a65;animation:arcl 1.1s ease-in-out infinite alternate"></i></div></div><style>@keyframes arcl{from{margin-left:0}to{margin-left:60%}}</style></div>\n')
rep('<script type="importmap">', '<script>window.ARCADE = true;\ntry { window.localStorage.length; } catch (e) { const m = new Map(), st = { getItem: (k) => (m.has(k) ? m.get(k) : null), setItem: (k, v) => { m.set(k, String(v)); }, removeItem: (k) => { m.delete(k); }, clear: () => m.clear(), key: (i) => [...m.keys()][i] ?? null, get length() { return m.size; } }; try { Object.defineProperty(window, "localStorage", { value: st, configurable: true }); } catch {} }</script>\n<script src="arcade-sdk.js"></script>\n<script type="importmap">')
# camera code never runs in the Arcade: drop its remote addresses
for u in ("https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/wasm",
          "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task"):
    rep(u, "")
import re
# camera-free build: no webcam, network camera (WebRTC/go2rtc) or pose model code at all
for fn, stub in (("startWebcam", "async function startWebcam() { throw new Error(\"no camera\"); }"),
                 ("whepCandidates", "function whepCandidates() { return []; }"),
                 ("whep", "async function whep() { throw new Error(\"no camera\"); }"),
                 ("go2rtcBase", "function go2rtcBase() { return null; }"),
                 ("startPlayer", "async function startPlayer() { throw new Error(\"no camera\"); }"),
                 ("loadModel", "async function loadModel() { throw new Error(\"no camera\"); }")):
    m = re.search(r"\n(async )?function " + fn + r"\(.*?\n}\n", s, re.S)
    assert m, fn
    s = s[:m.start()] + "\n" + stub + "\n" + s[m.end():]
rep('fetch("/api/streams")', "Promise.resolve(null)")
for bad in ("/api/webrtc", "fetch(", "RTCPeerConnection", "getUserMedia(", "VideoRTC", "application/sdp", "PoseLandmarker"):
    assert bad not in s, bad
(dist / "index.html").write_text(s)

for d in ("hang", "matrica"):
    shutil.copytree(root / d, dist / d)
shutil.copytree(here / "assets" / "fonts", dist / "fonts")
for f in ("three.module.min.js", "arcade-sdk.js"):
    shutil.copy(here / "assets" / f, dist / f)
for f in ("thumbnail.png", "icon.png"):
    if (here / f).exists():
        shutil.copy(here / f, dist / f)

with zipfile.ZipFile(here / "game.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(dist.rglob("*")):
        if p.is_file():
            z.write(p, p.relative_to(dist).as_posix())
print("files:", sum(1 for p in dist.rglob("*") if p.is_file()), "zip bytes:", (here / "game.zip").stat().st_size)
