# EQC Activities Hub

Every EQC classroom game, activity and Bootstrap clone site in one place.

The home page is the **trainer's big screen**: put it on the projector (or share it on the call), and students join each game from their phones by scanning a QR code. No student logins, no apps to install.

It's a simple Bootstrap page with four tabs. Each tab fills the screen, so nothing needs scrolling on the projector.

| Tab | What's on it |
|---|---|
| 🏠 **Home** | Three always-on QR codes (Emoji Guess, Two Truths & A Lie, Post a note), the noticeboard they post to, and the Name Picker |
| 🎮 **Games** | Trivia Live and Prompt Battle |
| 🧩 **Activities** | The other class activities |
| 🧬 **Clone sites** | The Bootstrap clone sites on GitHub |

**Live:** https://eqc-activities-hub.vercel.app

![The home page](docs/media/home.png)

## Contents

- [How a class session works](#how-a-class-session-works)
- [The games](#the-games)
  - [🏆 Trivia Live](#-trivia-live)
  - [📌 The noticeboard: Emoji Guess, Two Truths & A Lie, and notes](#-the-noticeboard-emoji-guess-two-truths--a-lie-and-notes)
  - [🤖 Prompt Battle](#-prompt-battle)
  - [🎰 Name Picker (slot machine or claw)](#-name-picker-slot-machine-or-claw)
- [Trainer PIN](#trainer-pin)
- [Bootstrap clone sites: get one on your computer](#bootstrap-clone-sites-get-one-on-your-computer)
- [Other class activities](#other-class-activities)
- [How it's built](#how-its-built)
- [Run it, test it, deploy it](#run-it-test-it-deploy-it)

---

## How a class session works

1. Open **https://eqc-activities-hub.vercel.app** on the computer connected to the projector.
2. The **Home** tab already shows three QR codes for the noticeboard. For Trivia or Prompt Battle, open **Games** (or press **2**) and click a tile. Press **1** to **4** to jump between tabs.
3. Students scan a QR code with their phone camera and play on their phones. Click a QR code to make it big, with a short link they can type. Everything they send shows up live on the big screen.
4. Buttons that change things for everyone ask for the [trainer PIN](#trainer-pin) the first time.

Online class? Share the home page on the call. Every QR code also shows a short link and a 4-letter code that students can type.

The 🔊 button in the top corner mutes all music and sound effects. The ☀️/🌙 button switches between light and dark: it copies the computer's setting until you pick one, and remembers your pick.

---

## The games

### 🏆 Trivia Live

Kahoot-style quiz. Students answer on their phones, scoring speed points and keeping streaks.

![Trivia Live: question, answers, reveal and leaderboard](docs/media/trivia.gif)

**Running it**

1. Click **Trivia Live**.
2. Pick up to 5 categories, the number of questions (5, 10, 15 or 20) and the time per question (20, 30 or 60 s).
3. Click **Start lobby**. Students scan the QR code and their names pop up on screen.
4. Click **Start game**. Each question:
   1. A 3-2-1 countdown plays, then the question goes up with four coloured answer shapes.
   2. Students tap their answer.
   3. When everyone has answered, or time runs out, the answer bars reveal who picked what.
5. Click **Leaderboard** to see the scores slide into place, then **Next question**.
6. The end shows a podium revealed 3rd → 2nd → 1st, with fanfare and confetti.

| Setup | Lobby |
|---|---|
| ![Trivia setup](docs/media/trivia-setup.png) | ![Trivia lobby with the QR code](docs/media/trivia-lobby.png) |

On students' phones:

<p>
  <img src="docs/media/trivia-phone.png" width="230" alt="Answer buttons on a phone">
  <img src="docs/media/trivia-phone-correct.png" width="230" alt="Correct answer with points and confetti">
  <img src="docs/media/trivia-phone-wrong.png" width="230" alt="Wrong answer">
</p>

---

### 📌 The noticeboard: Emoji Guess, Two Truths & A Lie, and notes

The noticeboard is on the **Home** tab, under three QR codes that are always on screen. Students post to it from their phones, and you reveal the answers one card at a time.

![Opening and revealing cards on the noticeboard](docs/media/noticeboard-reveal.gif)

**Running it**

1. Students scan one of the QR codes above the board (click a QR code to show it full size).
2. They post from their phones. Cards pin themselves to the board as they arrive, with the newest first. The filter chips show one kind at a time.
3. Click a card to blow it up for the projector. The class guesses out loud.
4. Click **✨ Reveal** to flip it:
   - **Emoji Guess** shows the answer.
   - **Two Truths** stamps the lie **LIE!** and the others **TRUE**.
5. Use **🧹 Clear board** at the start of a new class.

These QR codes never change, so you can put them on a slide:

| Game | Student link |
|---|---|
| Emoji Guess | `/class-games/emoji.html` |
| Two Truths & A Lie | `/class-games/truths.html` |
| Post a note | `/class-games/note.html` |

**😀 Emoji Guess on a phone.** Students pick a category, type the secret answer, and build the clue with the **＋ Add emoji** button. It opens the full emoji set with search, so no keyboard typing is needed.

<p><img src="docs/media/emoji-picker.gif" width="300" alt="Building an emoji clue on a phone"></p>

**🎭 Two Truths & A Lie on a phone.** Students write two true things about themselves. The **AI writes a believable lie in the same style** (same length, tone, even lowercase if they type that way). It stays secret, even from them, until you reveal it. If the AI is ever unavailable, a built-in bank of ordinary-sounding lies is used, so it always works.

**📝 Post a note on a phone.** Students tap **✏️ Write** for a short message (up to 140 characters) or **🎨 Draw** for a sketch pad with 6 colours, a thin or thick pen, undo and clear. Their name is optional; without one the card says "from someone". Notes pop up straight away, there's nothing to reveal, and the ✕ on a card removes it (trainer PIN).

![The noticeboard](docs/media/noticeboard.png)

---

### 🤖 Prompt Battle

A prompt-writing game. You set a challenge, students write prompts on their phones, the AI answers each one, and the class votes for the best answer. The reveal shows the winner **and the prompt that made it**, which is the teaching moment.

![A full Prompt Battle round](docs/media/prompt-battle.gif)

**Running it**

1. Click **Prompt Battle**.
2. Pick a challenge (there are 30+ built in; 🔀 shuffles), or write your own, and choose 60, 90 or 120 seconds.
3. Click **Open lobby**. Students scan in and their names pop up.
4. Click **Start round**. Each student writes a prompt and taps **Try it** to see the AI's answer. They get up to 3 tries, then **Submit this one**.
5. Answers appear on the big screen with **no names**. You can hide any answer with its ✕.
6. Click **Start voting**. Everyone gives one ⭐ on their phone.
7. Click **Reveal winner**. A drumroll plays, then the winner, their prompt, and a leaderboard across rounds appear.
8. Click **Next round** for another challenge, or **🏁 End battle** for the podium. End battle works from any screen.

If you refresh or close the home page mid-game, the battle comes back where it was.

<p>
  <img src="docs/media/battle-phone.png" width="230" alt="Writing a prompt on a phone">
  <img src="docs/media/battle-reveal.png" width="520" alt="The winner reveal">
</p>

---

### 🎰 Name Picker (slot machine or claw)

Picks who answers the next question. It sits on the **Home** tab, next to the noticeboard, and `/#picker` opens Home. The machine and **Spin!** stay on show; **✏️ Names** opens the list over them, and **⛶ Full screen** shows the machine and the list side by side.

| 🎰 Slot machine | 🕹️ Claw machine |
|---|---|
| ![Slot machine spin](docs/media/slot.gif) | ![Claw machine grab](docs/media/claw.gif) |

- **Add names:** type one, or paste the whole class list (one per line). Students can also add themselves with **📱 Students: add yourself**, which opens a QR code to `/class-games/picker.html`.
- **Spin! / Grab!** picks a name, plays the animation, and shows a "You're up!" banner.
- **Tally:** each name shows **picked N× this round**.
- **Fair mode** (on by default): picked names sit out until everyone has had a turn, then it starts again.
- **🔄 New round** resets the tallies (inside ✏️ Names). **⛶ Full screen** fills the projector.

![Name Picker](docs/media/picker.png)

---

## Trainer PIN

Anything that changes things for everyone asks for a 4-digit PIN once per computer:

- Reveal, Clear board, deleting a card
- Spin, New round, removing names
- Starting and ending games, and opening the Trivia big screen

**The default PIN is `2468`.** The 🔒/🔓 chip on the home page shows whether this computer is unlocked; click it to lock again.

To change the PIN:

1. Open a terminal and run `printf 1234 | sha256sum` (with your new PIN instead of 1234).
2. Paste the long code it prints into `TRAINER_PIN_HASH` in [`assets/hub.js`](assets/hub.js).

It's a speed bump that stops a curious student clearing the board, not real security.

---

## Bootstrap clone sites: get one on your computer

These are **not hosted on the live site**. They copy real brands (logos, page titles, log-in buttons), and Google's Safe Browsing treated that as phishing and flagged the whole hub. Students download them and open them on their own computer instead.

| Site | What it is | Code |
|---|---|---|
| 🍏 **Apple** | A multi-page Bootstrap 5 build, commented line by line | [bootstrap-clone-apple/](bootstrap-clone-apple/) |
| 🩺 **nib Health** | Three pages of health cover layouts | [bootstrap-clone-nib-health/](bootstrap-clone-nib-health/) |
| 🏝️ **Skywings Resorts** | A luxury travel site with destinations, packages and a blog | [bootstrap-clone-skywings/](bootstrap-clone-skywings/) |
| 🌲 **Forbidden Forest** | The night-time forest trail experience, rebuilt in Bootstrap | [bootstrap-clone-forbidden-forrest/](bootstrap-clone-forbidden-forrest/) |

### How to download one (students)

You need **Git** installed (check by typing `git --version` in a terminal).

1. Open **VS Code**.
2. Open a terminal: **Terminal → New Terminal** (or press ``Ctrl+` ``, or ``⌃` `` on a Mac).
3. Go to the folder where you keep your work, for example `cd Documents`.
4. Copy the commands for your site below, paste them into the terminal and press **Enter**. Run them one line at a time if you prefer.

The commands download **only that site's folder**, not the whole hub. They work in the Windows (PowerShell or Git Bash) and Mac terminals.

**🍏 Apple**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/thedalycreative/eqc-activities-hub.git apple-clone
cd apple-clone
git sparse-checkout set --no-cone bootstrap-clone-apple/
code bootstrap-clone-apple
```

**🩺 nib Health**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/thedalycreative/eqc-activities-hub.git nib-health-clone
cd nib-health-clone
git sparse-checkout set --no-cone bootstrap-clone-nib-health/
code bootstrap-clone-nib-health
```

**🏝️ Skywings Resorts**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/thedalycreative/eqc-activities-hub.git skywings-clone
cd skywings-clone
git sparse-checkout set --no-cone bootstrap-clone-skywings/
code bootstrap-clone-skywings
```

**🌲 Forbidden Forest**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/thedalycreative/eqc-activities-hub.git forbidden-forest-clone
cd forbidden-forest-clone
git sparse-checkout set --no-cone bootstrap-clone-forbidden-forrest/
code bootstrap-clone-forbidden-forrest
```

**What each line does**

| Line | What it does |
|---|---|
| `git clone … --sparse … apple-clone` | Makes a new folder called `apple-clone` and connects it to the hub, without downloading every file yet. `--depth 1` skips the history, so it's quick. |
| `cd apple-clone` | Moves into that new folder. |
| `git sparse-checkout set --no-cone bootstrap-clone-apple/` | Downloads just the site you want. |
| `code bootstrap-clone-apple` | Opens the site in a new VS Code window. |

**Tips**

- **`code` not found on a Mac?** In VS Code press `⌘⇧P`, run **Shell Command: Install 'code' command in PATH**, then try again. Or use **File → Open Folder…** and pick the site folder.
- **See it in your browser:** right-click `index.html` → **Open with Live Server** (install the *Live Server* extension first), or just double-click `index.html`.
- **Want everything at once?** `git clone https://github.com/thedalycreative/eqc-activities-hub.git` downloads the whole hub, all sites included.
- **Get the latest version later:** inside the clone folder, run `git pull`.

---

## Other class activities

| Folder | What it is | Path |
|---|---|---|
| `hiring-generator/` | Bootstrap Hiring Ceremony: hand out Bootstrap projects as a live reveal | [/hiring-generator/](https://eqc-activities-hub.vercel.app/hiring-generator/) |
| `yearbook-wall/` | Yearbook Wall icebreaker: students build a tile (and see it as plain HTML) that pops up on the projector | [/yearbook-wall/wall.html](https://eqc-activities-hub.vercel.app/yearbook-wall/wall.html) |
| `quokka-careers/` | Quokka Careers: apply for ridiculous jobs, then roleplay the interview | [/quokka-careers/](https://eqc-activities-hub.vercel.app/quokka-careers/) |
| `flexbox-exercise/` | Flexbox Practice: live-typing exercises, a playground that writes the CSS, and the 🚗 Park the cars game (10 levels) | [/flexbox-exercise/](https://eqc-activities-hub.vercel.app/flexbox-exercise/) |
| `readme-builder/` | README Builder: tick a checklist, copy an AI prompt that writes a README like the Apple clone's, plus what goes in a great README | [/readme-builder/](https://eqc-activities-hub.vercel.app/readme-builder/) |
| `icon-lab/` | Icon Lab: how to add icons, how to make them accessible (with a screen reader demo), and the "What's this icon for?" game (Easy/Medium/Hard) | [/icon-lab/](https://eqc-activities-hub.vercel.app/icon-lab/) |
| `blockchain-lesson/` | **Lesson:** Blockchain Lesson 1, an interactive slide deck (ledgers, hashing, blocks, proof of work) with presenter notes (press N) | [/blockchain-lesson/](https://eqc-activities-hub.vercel.app/blockchain-lesson/) |
| `color-psychology/` | **Lesson:** Color Psychology in Marketing, a 10-slide deck on why colour in branding is about fit | [/color-psychology/](https://eqc-activities-hub.vercel.app/color-psychology/) |
| `wireframing/` | **Resource:** what a wireframe is, three real example site maps (PDF), a page wireframe built in HTML, a checklist and free tools | [/wireframing/](https://eqc-activities-hub.vercel.app/wireframing/) |
| `zoom-backgrounds/` | **Resource:** a ready-made "Please stand by" background, a maker that draws your own at 1920 × 1080, and how to set it in Zoom | [/zoom-backgrounds/](https://eqc-activities-hub.vercel.app/zoom-backgrounds/) |
| `bootstrap-templates/` | **Resource:** the Bootstrap 5.3 CDN starter page to copy, all 33 official example layouts, and how to make one yours | [/bootstrap-templates/](https://eqc-activities-hub.vercel.app/bootstrap-templates/) |

The first six used to be separate repos; their full commit history came across with them. The two lessons keep their own look, with the hub's back bar (`assets/hub-nav.css`) on top. The three resource pages use the game-show look plus `assets/resource-page.css`.

---

## How it's built

A plain static site: **HTML, CSS and vanilla JavaScript modules, with no build step**. The home page loads **Bootstrap 5.3 from the jsDelivr CDN** for its top bar and tabs, just like the clone sites students build. It's deliberately close to what students are learning.

Live data goes through **Supabase**, and one small **Vercel Function** talks to the AI.

```mermaid
flowchart LR
  BS["🖥️ Big screen<br/>index.html · quiz.html"]
  DB[("Supabase<br/>master-general · trivia<br/>activity_items<br/>game_sessions · game_players")]
  PH["📱 Student phones<br/>class-games/*.html<br/>quiz.html?mode=player"]
  AI["/api/ai<br/>Vercel Function"]
  GW["Vercel AI Gateway<br/>claude-haiku-5.5"]
  BS <-- "save + live updates" --> DB
  DB <-- "save + live updates" --> PH
  PH -- "truths → lie<br/>prompt → reply" --> AI
  AI --> GW
```

### What's where

| Path | What it does |
|---|---|
| `index.html`, `assets/home.js`, `assets/home.css` | The home page (big screen): Bootstrap tabs, light/dark switch, trainer buttons, game tiles, and mounting the noticeboard, picker and battle. The top of `home.css` explains how Bootstrap and `hub.css` share six class names (`.btn`, `.card`, `.row`, `.modal`, `.modal-backdrop`, `.toast`) |
| `assets/hub.css` | The shared game-show look every page uses: colours, fonts (Bungee + Baloo 2), chunky buttons, cards, pop-ups |
| `assets/resource-page.css` | Shared layout for the resource pages: jump pills, card grids, link cards, copy box, checklist |
| `assets/hub.js` | Shared helpers: safe text (`esc`), trainer PIN, pop-ups, toasts, QR codes, confetti |
| `assets/sound.js` | Music and sound effects, all generated in the browser with the Web Audio API (no audio files) |
| `assets/noticeboard.js` | The noticeboard: the QR strip, cards, filters, spotlight, Reveal, Clear board |
| `assets/note-logic.js` | The rules for a note: text length, optional name, and which pictures are allowed (checked on the phone and again on the big screen) |
| `assets/picker.js`, `assets/picker-logic.js` | The Name Picker (slot and claw animations) and its rules (fair mode, tallies, pasted lists) |
| `assets/battle-stage.js`, `assets/battle-logic.js` | The Prompt Battle big screen and its rules (rounds, votes, scores, the challenge list) |
| `quiz.html`, `assets/trivia-page.js`, `assets/trivia-logic.js`, `quiz-bank.js` | Trivia Live: the page, its scoring and leaderboard rules, and the question bank |
| `assets/lie-bank.js` | The backup lies used if the AI is unavailable |
| `class-games/*.html` | The student phone pages: `emoji`, `truths`, `note`, `battle`, `picker` |
| `api/ai.mjs` | The Vercel Function that asks the AI for a lie or a battle reply |
| `store-core.js` | Reading, writing and live-listening to Supabase, plus which project is which |
| `activity-store.js` | The hub's data, in the **master-general** project (every page except Trivia) |
| `trivia-store.js` | Trivia Live's data, in the **trivia** project |
| `assets/vendor/` | Bundled libraries: QR codes (qrcode-generator), confetti (canvas-confetti), the emoji picker (emoji-picker-element) |

### Data

Live data is split across two Supabase projects. Each has the same three tables:

| Supabase project | Used by | Tables set up by |
|---|---|---|
| **master-general** | The hub and every page on it: noticeboard, notes, Name Picker, Prompt Battle, Yearbook Wall | `supabase-schema.sql` |
| **trivia** | Trivia Live only | `supabase-trivia-schema.sql` (for reference; it was already set up) |

- `activity_items` is a simple key-value store: one row per card, name or answer, grouped by activity.
  - Noticeboard: `emoji`, `truths`, `note`
  - Name Picker: `picker`
  - Yearbook Wall: `yearbook`
  - One game of Prompt Battle: `battle-ABCD`
  - One game of Trivia: `quiz-ABCD` (in the trivia project)
- `game_sessions` and `game_players` hold the 4-letter game codes and who has joined.

Students don't log in, so the tables let anyone read and post, like a classroom whiteboard. Buttons that change things for everyone are guarded by the trainer PIN in the page. The project addresses and publishable keys are in `store-core.js`.

Live updates use Supabase Realtime. Screens also re-read the data when a phone wakes up or reconnects, so nobody gets stuck on an old screen.

### The AI

`api/ai.mjs` calls **Vercel AI Gateway** using the deployment's own sign-in token, so **there's no API key to set up**.

- **Two Truths lie:** the AI is told to copy the student's length, tone, grammar and casing, and to stay plausible, not jokey.
- **Prompt Battle reply:** at most 60 words and classroom-appropriate; inappropriate prompts get a light-hearted refusal.
- **Limits:** inputs are capped (truths 160 characters, prompts 300) and replies are short, so a class session costs cents.
- **Optional settings** (Vercel → Settings → Environment Variables):
  - `AI_MODEL` swaps the model.
  - `AI_GATEWAY_API_KEY` uses a specific key.
- **If AI ever errors:** Vercel dashboard → **AI Gateway** → make sure it's enabled for the team.

### Old links

The old addresses still work and redirect to their new homes (see `vercel.json`):

| Old address | Now goes to |
|---|---|
| `/dashboard.html`, `/game-dashboard.html`, `/play.html` | The home page |
| `/slot-pick/` | The Home tab, where the Name Picker is |
| `/class-games/prompts.html` | Prompt Battle |
| `/bootstrap-clone-…/` | That clone's folder on GitHub (the clones aren't hosted live; see above) |

---

## Run it, test it, deploy it

### Run it locally

```bash
git clone https://github.com/thedalycreative/eqc-activities-hub.git
cd eqc-activities-hub
npx serve .
```

Everything works locally except the AI, which only runs on Vercel or with `vercel dev`.

### Tests

```bash
pip install pytest playwright && python3 -m playwright install chromium   # once
sh tests/run-all.sh
```

- **Unit tests** (`tests/unit`, using Node's built-in test runner) cover the game rules: scoring, fair mode, voting, lies, and the AI function's checks.
- **Browser tests** (`tests/e2e`) drive every page in headless Chrome.
  - They swap the real database for a fake one (`tests/e2e/fake-store.js`), so they never touch class data.
  - Coverage includes every game flow, odd or hostile text, the AI being down, double-taps, refreshing mid-game, re-scanning a QR code, and the real animations.
  - The home page tests check the tabs (clicks, old `/#picker` links, number keys), that the page never scrolls at 1280×720, 1366×768 and 1920×1080, the light/dark switch, and that hub pop-ups, toasts and buttons still work next to Bootstrap.
  - The note tests post a written note and a drawing (with undo) from a phone, and check the board refuses unsafe pictures.
  - The activity tests open every Activities tile, check all 11 fit a 1280×720 projector, and try each new page (arrow keys in the lessons, the wireframe checklist, the Zoom background download, the Bootstrap gallery filters).
  - Bootstrap comes from the jsDelivr CDN, so the tests fetch it once per run and reuse it.

### Deploy

Push to `main` and Vercel deploys it (project **eqc-activities-hub**). Every branch or pull request also gets its own preview link.

`.vercelignore` keeps the Bootstrap clone folders (and the tests) off the live site. Don't host copies of real brands' sites on the hub: Google flags the whole address as dangerous.

### Add a new activity

1. Put the project in a new folder at the repo root.
2. Use **relative** links inside it (`styles.css`, `images/pic.jpg`), not root links (`/styles.css`), because the project is served from a subfolder.
3. Add a tile for it in `index.html`, in the Activities tab (`.activity-tiles`). Add `<span class="tag">Lesson</span>` or `Resource` for a corner sticker. Up to 12 tiles fit a 1280×720 projector.
4. Push to `main`.

---

Made by [Tim Daly](https://thedalycreative.com) for EQC classes.
