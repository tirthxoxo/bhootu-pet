# Bhootu Pet 👻

## 🚀 Live Demo
https://tirthxoxo.github.io/bhootu/

![Bhootu Pet live](https://tirthxoxo.github.io/screenshots/bhootu-pet.svg)

**Live demo:** https://tirthxoxo.github.io/bhootu/

## About
Bhootu is an original cute ghost desktop pet by Tirth Darji. He lives on your screen: wanders, sits and watches you work, perches on edges, dances, sleeps during breaks, plays in snow, chases your cursor, and talks in English speech bubbles.

## Features
- Autonomous behaviours: wander, sit-and-watch, perch, peek, chase cursor, inspect icons, play with files, gentle annoy mode
- Side menu: Talk, My Day, Memory diary, Tasks checklist, Behaviour, Senses, Settings
- Mood status panel, expressions, blinking, eyes follow cursor/finger
- Feed, play ball with score, dance mode with music, focus-break nap, snow day
- Day/night scenes, bow/hat/glasses accessories, water and break reminders
- Photo card download with "Bhootu by Tirth Darji" watermark
- Smooth 60fps, fullscreen-safe, settings/memory/tasks saved

## Stack
HTML · CSS · JavaScript · Kotlin (Android overlay) · Electron (Windows)

## How to install / run
### Use instantly (no install)
Open https://tirthxoxo.github.io/bhootu/ — works on phone and laptop. Phone: browser menu → Add to Home Screen, then Fullscreen.

### Run locally
```bash
git clone https://github.com/tirthxoxo/bhootu-pet.git
cd bhootu-pet
python -m http.server 8000
# open http://localhost:8000
```

### Android overlay (floats over other apps)
1. Open the `android/` folder in Android Studio
2. Wait for Gradle sync → Build → Build APK(s)
3. Install the APK on your phone
4. Allow **Display over other apps** → tap **Start Bhootu**

### Windows always-on-top
```bash
cd windows
npm install
npm start
# portable exe: npm run dist
```

## Author
Tirth Darji — [github.com/tirthxoxo](https://github.com/tirthxoxo) · https://tirthxoxo.github.io
© 2026 Darji Tirthkumar Ketankumar

## Languages & architecture
- **HTML/CSS/JavaScript** — web pet (live) + Electron Windows app
- **Kotlin** — Android overlay app (`android/`)
- **Python** — `companion/server.py` mood/tasks/reminders sync API
- **SQL (SQLite)** — `companion/schema.sql`
- **TypeScript** — `src/types.ts` shared mood/task/settings types

### Run companion server
```bash
python3 companion/server.py      # http://localhost:8002/health
cd companion && python3 -m unittest test_server -v
```
