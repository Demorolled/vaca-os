# Vaca OS — complete app list

List of all apps added to Vaca OS. It covers the Vaca own apps, the Vaca mini
apps, the Windows apps, the third-party desktop apps and the server apps.
Made 2026-12-22 from the live Vaca OS box (`vaca-apps list`, `~/Desktop`,
`~/Desktop/stuff`, `~/.local/share/vaca-apps/index.json`).

## 1. Vaca own apps (desktop)

These are the Vaca tools on the desktop and in the app list.

| Name | Command | What it does |
|---|---|---|
| Talk to the model | `vaca-chat` | Chat with the local LLM; the answer is spoken aloud. |
| Vaca App | `firefox http://127.0.0.1:8730/` | Same page the phone shows, opened in the browser. |
| Dictation | `vassist-dictate` | Type or speak, correct the text, save it or paste it into a word app. |
| Correct what I typed | `vaca-fix` | Correct text with the local model. |
| Look through the camera | `vaca-look` | Take a picture and hear what the vision model sees. |
| Watch the camera | `vaca-look --watch 5` | Look every 5 seconds and speak when the view changes. |
| Hands and face (camera) | `vaca-mediapipe` | Track hands and face with the camera. |
| VACA Passwords | `vaca-passwords-window` | Encrypted logins for this profile, unlocked by the vault keeper. |
| Vaca Control Panel | `vaca-settings` | Camera features, face enrol, recordings, voice, firewall and more. |
| Vassist Options | `vaca-options` | Options window for the Vaca tools. |
| Vaca Repair | `vaca-repair` | Keep backups of files and repair damaged files automatically. |
| Review a build record | `vaca-review-pick` | Read a build record and say what to do next. |
| Vaca App Builder | `vaca-app-builder` | Plug in an LLM and make a new small app. |
| Vaca App Bar | `vassist-appbar` | Choose the six buttons on the bottom bar. |
| Voice Forge | `vaca-voice-panel` | Make a voice and shape the voice this profile speaks with. |
| Vaca theme creator | `vaca-theme` | Make a theme: colours, avatar face, wallpaper. |
| Animated wallpaper | `vaca-wall` | Play a GIF, WebP, APNG or a folder of frames behind the desktop. |
| Widget builder | `vaca-widgets` | Choose a widget, say where it connects, put it on the desktop. |
| Update Manager | `vassist-update` | See and install updates for this machine. |
| Sound & Volume | `vaca-mixer` | Output volume, per-app volume and the microphone. |
| Screenshot | `vaca-screenshot` | Print = full, Alt+Print = window, Shift+Print = region. |
| Screen control | `vaca-screen` | Look at the screen, click and type. |

Vaca commands that are not desktop buttons but are part of the OS:
`vaca-akaso`, `vaca-apps`, `vaca-blink`, `vaca-comfyui`, `vaca-comfyui-run`,
`vaca-corrections-build`, `vaca-doc`, `vaca-face`, `vaca-guard`, `vaca-habits`,
`vaca-install`, `vaca-llm-audit`, `vaca-mail`, `vaca-open-url`,
`vaca-open-webui`, `vaca-panel`, `vaca-personal`, `vaca-record`, `vaca-session`,
`vaca-speak`, `vaca-trash`, `vaca-verbs`, `vaca-winapp`.

## 2. Vaca mini apps (28)

Small local apps in `~/.local/share/vaca-apps` (source in `apps/` in this
repo). Their launchers are in `~/Desktop/stuff`.

| App | File | What it does |
|---|---|---|
| Vaca Base Converter | `vaca-base-converter.py` | Convert a number between decimal and hex. |
| Vaca BMI | `vaca-bmi.py` | Work out body mass index from height and weight. |
| Vaca Breathe | `vaca-breathe.py` | Slow breathing guide that changes every 4 seconds. |
| Vaca Budget Split | `vaca-budget-split.py` | Split a bill between a number of people. |
| Vaca Checklist | `vaca-checklist.py` | Tick off a few daily tasks. |
| Vaca Clock | `vaca-clock.py` | Show the current time and date, updated every second. |
| Vaca Coin Flip | `vaca-coin-flip.py` | Flip a coin and show heads or tails. |
| Vaca Countdown | `vaca-countdown.py` | Count down from 60 seconds and show the time left. |
| Vaca Dice Pair | `vaca-dice-pair.py` | Roll two six-sided dice. |
| Vaca GCD | `vaca-gcd.py` | Find the greatest common divisor of two numbers. |
| Vaca Lorem | `vaca-lorem.py` | Make a short paragraph of placeholder text. |
| Vaca Memory Game | `vaca-memory-game.py` | Show four colors and check the order you click them. |
| Vaca Note Pad | `vaca-note-pad.py` | Type a short note and save it to a file in the home folder. |
| Vaca Number Guess | `vaca-number-guess.py` | Pick a secret number from 1 to 100; says high or low. |
| Vaca Palindrome | `vaca-palindrome.py` | Tell if a word is a palindrome. |
| Vaca Password Maker | `vaca-password-maker.py` | Make a random 16 character password. |
| Vaca Pomodoro | `vaca-pomodoro.py` | 25 minute focus timer with Start and Reset. |
| Vaca Prime Check | `vaca-prime-check.py` | Tell if a number is prime. |
| Vaca Quiz | `vaca-quiz.py` | Three simple general questions and a score. |
| Vaca Random Color | `vaca-random-color.py` | Show a random color with its hex code. |
| Vaca Random Quote | `vaca-random-quote.py` | Show one short friendly quote from a built-in list. |
| Vaca Rock Paper Scissors | `vaca-rock-paper-scissors.py` | Play rock paper scissors against the computer. |
| Vaca Stopwatch | `vaca-stopwatch.py` | Count seconds with Start and Stop. |
| Vaca Temperature | `vaca-temperature.py` | Convert Celsius to Fahrenheit. |
| Vaca Tic Tac Toe | `vaca-tic-tac-toe.py` | Two people play tic tac toe on a grid of buttons. |
| Vaca Tip Calculator | `vaca-tip-calculator.py` | Work out a tip and total from the bill amount. |
| Vaca Unit Converter | `vaca-unit-converter.py` | Convert kilometers to miles. |
| Vaca Word Counter | `vaca-word-counter.py` | Count words and letters in typed text. |

## 3. Windows apps (Wine)

All run on the client with Wine. Apps in `~/Desktop/stuff` and
`~/.local/share/applications`.

| App | Launcher | Notes |
|---|---|---|
| Notepad++ 8.9.9.1 | `vaca-winapp-notepadpp` | Text editor. |
| 7-Zip 26.06 | `vaca-winapp-sevenzip` | File archiver. |
| VLC 3.0.24 | `vaca-winapp-vlc` | Media player. |
| Winetricks | `winetricks` | Wine setup helper. |
| Windows Apps | `windows-apps` | List of the installed Windows apps. |
| Install a Windows Program | `windows-install` | Install a Windows program with Wine. |
| Notepad++ (Wine) | `wine-notepad` | Open Notepad++ with a file. |

## 4. Third-party desktop apps installed

| App | Package / id | Notes |
|---|---|---|
| Firefox | snap `firefox` | Browser. |
| VLC | `vlc` | Media player. |
| GIMP | `gimp` | Image editor. |
| OBS Studio | `com.obsproject.Studio` | Screen capture and streaming. |
| Visual Studio Code | `com.microsoft.VSCode` | Code and text editor. |
| LibreOffice | Writer, Calc, Impress, Draw, Math | Office suite. |
| Simple Scan | `simple-scan` | Document scanner. |
| Bluetooth | `blueman-manager`, `blueman-adapters` | Bluetooth devices. |
| Task Manager TMOG | `com.tmog.taskmanager` | System monitor and task manager. |
| zensmu | `zensmu-gui` | AMD Ryzen SMU telemetry and tuning. |
| NVIDIA Settings | `nvidia-settings` | GPU display, power and fan control. |
| Timeshift | `timeshift-gtk` | System snapshots. |
| Disks | `org.gnome.DiskUtility` | Disk manager. |
| Synaptic | `synaptic` | Package manager. |
| Software & Updates | `software-properties-gtk` | Repositories and drivers. |
| Software Updater | `update-manager` | System updates. |
| Language Support | `gnome-language-selector` | Language packages. |
| Printers | `system-config-printer` | Printer setup. |
| htop | `htop` | Process viewer in the terminal. |
| Thunar, Mousepad, Ristretto, Evince, File Roller, Catfish, Galculator, XTerm, UXTerm, Xfce Terminal | XFCE / desktop tools | File manager, editor, image viewer, PDF viewer, archive manager, search, calculator, terminals. |
| XFCE settings (Display, Keyboard, Mouse, Power, Appearance, Window Manager, Workspaces, Accessibility, Notifications, Clipboard, Settings Manager) | `xfce-*` | Desktop settings. |
| Volume Control, X11VNC Server, dconf Editor | `pavucontrol`, `x11vnc`, `ca.desrt.dconf-editor` | Audio, remote screen, settings editor. |

## 5. Server apps and services

| App / service | Where | What it does |
|---|---|---|
| Vassist model host | `/usr/local/sbin/vassist-modelhost` | Serves the chat LLM (Qwen 7B tone5 + next5 LoRA) on port 8080. |
| ComfyUI | `/opt/comfyui` | Image generation workflows on the server GPU. |
| Open WebUI | `/opt/open-webui` | Chat web page for local models, port 3080. |
| Vassist voice (TTS) | `vassist-voice`, `vassist-tts-host` | Text to speech. |
| Phone page | `vassist-phone` | Phone bridge page on port 8730. |
| VNC and Tailscale | `vassist-x11vnc`, `tailscaled`, `vassist-tailnet-serve` | Remote desktop and private network. |
| Firewall | `vassist-firewall` | Network rules. |
| Mail | `vaca-mail` | Mail setup and send. |

## 6. Vaca app families (voice/agent verbs, 12)

`comfyui`, `open-webui`, `mail`, `document`, `guard`, `record`, `screen`,
`settings`, `system`, `vaca-panel`, `vaca-repair`, `vscode`.

## Totals

- Vaca own desktop apps: 21
- Vaca mini apps: 28
- Windows apps: 7
- Third-party desktop apps and desktop tools: about 40
- Server apps and services: 8
- `vaca-apps list` total on the box: 129 applications
