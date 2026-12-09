# Mozgásjáték – nyugodt, ülve játszható 3D torna

Böngészőben futó 3D mozgásjáték idősebbeknek (Nyugodt torna) és diákoknak (Frissítő szünet).
A kamera felismeri a játékos mozdulatait, egy kedves figura tükrözi őket, a társ pedig bemutatja a gyakorlatokat.

- `index.html` – a teljes játék (Three.js + MediaPipe Pose)
- `www/` – ezt kell a go2rtc.exe mellé másolni (`www/jatek.html` = `index.html` másolata, plusz a hangok)
- `hang/hu`, `hang/en` – előre elkészített mesehangok
- `OLVASS_EL.txt` – telepítési útmutató (go2rtc, Xiaomi kamera, webkamera)

Online (laptop/telefon kamerájával): https://yokodi.github.io/3dgame/

Otthon go2rtc-vel: `http://<go2rtc-gép>:1984/jatek.html`. Bemutató kamera nélkül: `jatek.html?demo=1`.

A matricák képei: Twemoji (Twitter), CC-BY 4.0 – https://github.com/twitter/twemoji
