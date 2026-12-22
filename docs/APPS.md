# Vaca OS — app scan and bare-metal / server split

Scan date: 2026-12-21. Source: box `vaca` (`vaca-apps list`, launchers in
`~/Desktop` and `~/Desktop/stuff`, apt manual list, snap, flatpak, wine apps,
vassist app verbs, systemd units). 129 desktop entries in total; flatpak none.

Mark:

- **BM** = bare metal. Must run on the client's own hardware (latency, GPU,
  camera/mic, USB, local disk).
- **SRV** = server. One copy on the server; clients use it over the network.
- **EITHER** = works well in both places.

Rule of thumb: if the app draws frames, plays audio, reads a camera/mic, or
talks to a device, it goes on the client. If the app holds a big model or
does heavy compute, it goes on the server.

## 1. Vaca OS own tools (Desktop launchers)

| App | Runs on | Why |
|---|---|---|
| vaca-chat (talk to the model) | UI BM, model SRV | window local, LLM on modelhost |
| vaca-dictate (dictation) | BM | mic capture; live text needs low delay |
| vaca-fix (correct text) | BM | local text edit |
| vaca-look, vaca-watch (camera) | BM | camera hardware |
| vaca-mediapipe (hands/face) | BM | camera hardware |
| vaca-passwords | BM | local vault, never leaves the machine |
| vaca-settings, vaca-options | BM | controls the local desktop |
| vaca-repair | BM | checks and fixes local files |
| vaca-review | EITHER | reads a build record |
| vaca-theme, vaca-wall, vaca-widgets, vaca-app-builder | BM | draw the local desktop |
| vaca-voice-panel (Voice Forge) | BM (voice model can be SRV near client) | speech output delay |
| vaca-app (phone page in Firefox) | SRV (page) + BM (browser) | `vassist-phone` service |
| vaca-screenshot, vaca-screen | BM | local screen |

## 2. Vaca mini apps (in `~/Desktop/stuff`)

All **BM**. They are small tools with no network use and no big compute:
App Bar, Base Converter, BMI, Breathe, Budget Split, Checklist, Clock, Coin
Flip, Countdown, Dice Pair, GCD, Hello, Lorem, Memory Game, Note Pad, Number
Guess, Palindrome, Password Maker, Pomodoro, Prime Check, Quiz, Random Color,
Random Quote, Rock Paper Scissors, Stopwatch, Temperature, Tic Tac Toe, Tip
Calculator, Unit Converter, Update, Word Counter.

## 3. Windows apps (Wine)

All **BM**. Wine needs the local display, GPU and audio:
Notepad++ 8.9.9.1, 7-Zip 26.06, VLC 3.0.24, Winetricks, windows-install,
windows-apps, wine-notepad.

## 4. Third-party apps installed

**BM**
- Firefox (snap) — browser rendering and video.
- VLC (system), Parole — video playback.
- GIMP — large images, needs quick screen updates.
- OBS Studio — screen capture and GPU encode.
- Simple Scan — scanner. Printers — printer. Bluetooth (blueman) — hardware.
- VS Code — editor window (heavy builds can be EITHER).
- LibreOffice (Writer, Calc, Impress, Draw, Math) — BM or EITHER; fine on a
  thin client but best local.
- Mousepad, Ristretto, Evince, File Roller, Catfish, Thunar, Galculator,
  XTerm, UXTerm, xfce4-terminal — light desktop tools, BM/EITHER.
- XFCE settings (display, keyboard, mouse, power, appearance, workspaces),
  Network config, Volume Control, Screenshot, Clipboard — BM.
- htop, xfce4-taskmanager, tmog (Task Manager TMOG), zensmu-gui — BM: they
  show the local machine's own resources.
- Timeshift, Disks, Synaptic, Software & Updates, Language Support — BM:
  local disk and root.
- Wine — BM.

**SRV**
- ComfyUI (`/opt/comfyui`, GPU) — image generation on the server GPU; client
  uses the web page.
- Open WebUI (`/opt/open-webui`) — model web page; can stay on the server.
- Vassist model host (Qwen 7B + next5 LoRA) — LLM answer stream; network
  delay does not hurt (text, not frames).
- `vassist-voice` (TTS), `vassist-phone`, `vassist-tailnet-serve`,
  `vassist-x11vnc`, `tailscaled`, firewall — server services.

**EITHER**
- FFmpeg, Python, Node.js/npm, build-essential — tools; heavy jobs on the
  server, quick jobs local.
- Whisper.cpp (dictation model): faster on server GPU, but live dictation is
  delay-sensitive, so keep it on the client when the client has a GPU.
- MediaPipe: BM, camera.

## 5. Vassist app families (voice/agent verbs, 12)

| Family | Runs on | Why |
|---|---|---|
| comfyui | SRV | GPU |
| open-webui | SRV | model web page |
| mail | SRV | network service |
| document | EITHER | local files |
| guard | BM | checks local files |
| record | BM | records the local screen |
| screen | BM | drives the local screen |
| settings | BM | local settings |
| system | BM | local system |
| vaca-panel | BM | local panel |
| vaca-repair | BM | local repair |
| vscode | BM / EITHER | local window |

## 6. Result for the Vaca OS server

- **Client (bare metal) needs:** desktop, Firefox, VLC, Wine apps, camera,
  dictation, OBS, GIMP, the Vaca mini apps, monitors, device settings.
- **Server keeps:** LLM model host, ComfyUI, Open WebUI, training, mail,
  phone page, VNC, Tailscale.
- **Games:** no full games are installed now (only the Vaca mini games). Any
  game must run on the client with its own GPU. A net-booted client also
  uses its own GPU; the server gives only the OS image and shared files.
