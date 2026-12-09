# Mozgásjáték – nyugodt, ülve játszható 3D torna

Böngészőben futó 3D mozgásjáték idősebbeknek (Nyugodt torna) és diákoknak (Frissítő szünet).
A kamera felismeri a játékos mozdulatait, egy kedves figura tükrözi őket, a társ pedig bemutatja a gyakorlatokat.

- `index.html` – a teljes játék (Three.js + MediaPipe Pose)
- `www/` – ezt kell a go2rtc.exe mellé másolni (`www/jatek.html` = `index.html` másolata, plusz a hangok)
- `hang/hu`, `hang/en` – előre elkészített mesehangok
- `OLVASS_EL.txt` – telepítési útmutató (go2rtc, Xiaomi kamera, webkamera)

Online (laptop/telefon kamerájával): https://yokodi.github.io/3dgame/

Otthon go2rtc-vel: `http://<go2rtc-gép>:1984/jatek.html`. Bemutató kamera nélkül: `jatek.html?demo=1`.


## Képek

| | |
|---|---|
| ![Kezdőképernyő](kepek/01_kezdo.jpg) | ![Torna](kepek/02_torna.jpg) |
| Kezdés: a társ és a te figurád a tisztáson | Torna: a társ mutatja, a hang elmondja |
| ![Pózolás](kepek/03_pozolas.jpg) | ![Matrica](kepek/04_matrica.jpg) |
| A végén közös pózolás, a társ mindig más mutatványt csinál | Szelfi évszakos és különleges matricával |
| ![Fotóalbum](kepek/05_album.jpg) | ![Beállítások](kepek/06_beallitasok.jpg) |
| Fotóalbum hónapok szerint, a havi haladással | Beállítások (a gondozónak) |

![Kamerás felismerés](kepek/07_kamera.jpg)

Kamerával: jobb alul a kamerakép a felismert csontvázzal, a róka ugyanúgy tárja ki a karját. (A képen kamera helyett egy fotót kapott a játék: „Man standing with arms extended…”, Shixart1985, CC BY 2.0, Wikimedia Commons.)

A matricák képei: Twemoji (Twitter), CC-BY 4.0 – https://github.com/twitter/twemoji
