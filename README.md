# MyCamIsAlive

**Your camera already sees your home. Give it a personality.**

**English** · [Español](README.es.md)

<p align="center">
  <img src="docs/images/panel-home.jpg" alt="MyCamIsAlive Home Panel showing a room preview, Companion/Guardian/Privacy mode buttons, Talk to Mochi input and today's activity" width="860" />
  <br/>
  <sub><i>The built-in Home Panel on your home Wi-Fi: live view, one-tap modes, voice and text chat, and today's highlights (shown with a sample room preview).</i></sub>
</p>

Your pan-tilt camera sits on a shelf watching the living room all day and does nothing with what it sees. MyCamIsAlive turns it into a small, expressive presence in your home: it turns toward whoever calls it, chats in real time, plays games with the room, keeps an eye on the house and gets to know its people — only if they want it to.

MyCamIsAlive is free and open source under the MIT license. It runs on a computer or server in your home using your own AI accounts (or local models, or no AI at all in pet mode). There's no subscription, no ads and no MyCamIsAlive cloud.

> [!NOTE]
> **Real camera demo coming.** The screenshots below show the real Home Panel web interface with sample room data. The first video will show a real camera turning toward the person who calls it, answering, playing and keeping watch — no generated video footage.

---

## Picture a day at home

<table>
<tr>
<td width="33%" valign="top">
<b>A quiet evening on the sofa</b><br/><br/>
Say its name and it turns to look at you. Chat naturally, interrupt mid-sentence, or ask it to remember a note. Personal memories stay on your computer and are shared only with that person and the owner.
</td>
<td width="33%" valign="top">
<b>Game time in the living room</b><br/><br/>
Start <i>Red Light, Green Light</i> or <i>Statues</i> by voice or from the home panel. The camera becomes the referee: it turns away, calls the lights, spins around and catches whoever is still moving.
</td>
<td width="33%" valign="top">
<b>Coming home after a day out</b><br/><br/>
Ask <i>“Anything happen today?”</i> and it walks you through what it noticed: a loud noise in the afternoon, a lamp left on, someone in view at 3:12 p.m. — without profiling strangers across visits.
</td>
</tr>
</table>

---

## What it can do

### It turns to you and holds a real conversation

Look toward the camera or call it by name (Mochi by default, or any name you pick). It looks for your face, turns toward you and talks through the camera's own speaker using the realtime voice model you choose — fast turns, 70+ languages with optional reasoning, or continuous full-duplex conversation that keeps listening while it speaks. Nearly 30 head gestures, emotions and procedural creature sounds give it body language beyond words, and long conversations continue past each provider's session limit.

With `--proactive-vision` on supported Gemini Live models or OpenAI GPT-Live 1.2 over WebRTC, it can also glance at the room during an open conversation (up to one frame per second) and offer a brief remark when something changes, pausing whenever you turn image sharing off.

### It plays — even with no AI at all

Pet mode needs no API key and sends nothing to the cloud. The camera greets you when you walk in, peeks at motion, yawns when it's bored and says good night when the lights go out, with procedural sounds and a babble voice unique to its name. When the family wants to play, launch **Red Light, Green Light** or **Statues** from the CLI, by voice or from the home panel.

<p align="center">
  <img src="docs/images/panel-play.jpg" alt="MyCamIsAlive Play screen with Red Light, Green Light and Statues game cards, rounds selector, Little ones toggle and camera picker" width="660" />
  <br/>
  <sub><i>Pick a game, choose the number of rounds, flip on the gentler timer for little ones and let the camera referee.</i></sub>
</p>

### It keeps an eye on the house

Enable Guardian observation (`--mind`) and a vision model periodically checks the room: light changes, dawn, loud noises, a lamp left on, and whether someone in view is family or a stranger. A panorama scan maps named spots in the room, so *“look at the door”* actually points to the door. When alerts are enabled, it sends short text notices — never pictures. It's a watchful companion, not a replacement for a security alarm.

<p align="center">
  <img src="docs/images/panel-today.jpg" alt="MyCamIsAlive Today timeline showing an overnight summary and chronological home events" width="660" />
  <br/>
  <sub><i>A calm summary of last night and a timeline of what happened at home today.</i></sub>
</p>

### A home panel for the whole family

`mycamisalive start` serves a private web page on your home Wi-Fi for phones, tablets and laptops — no app store required. Pair each device once with a QR code to see the live view, what the pet is doing, today's timeline, games, family privacy switches and a weekly routine. The owner sees everything; everyone else sees Home, Today, Play and their own settings.

| Mode | What the camera does |
| --- | --- |
| **Companion** | Full personality: turns toward whoever calls it, chats, follows faces, plays games and reacts to the room. |
| **Quiet** | Stays calm and unobtrusive; answers only when someone calls it by name (requires local speech recognition). |
| **Guardian** | Watches the house quietly, logs notable events and sends optional short text alerts — no idle chatter. |
| **Privacy** | Stops listening and watching, parks the head down and covers the lens on supported Tapo cameras. |

<p align="center">
  <img src="docs/images/panel-routine.jpg" alt="MyCamIsAlive Routine screen showing a color-coded weekly schedule of Companion, Guardian and Quiet hours plus away mode" width="680" />
  <br/>
  <sub><i>Set a weekly schedule once, switch modes manually with one tap, or turn on “I'm away a few days” before a trip.</i></sub>
</p>

### It knows its people — strictly on their terms

People enroll themselves before MyCamIsAlive recognizes them. Anyone can view and delete what it remembers about them, and switch off face recognition, face following or learning per person, per place or for everyone. An unknown face or voice is compared locally and discarded, never linked across visits. What's said in one place stays in that place, and an owner PIN protects sensitive panel changes and looking at other rooms or places.

<p align="center">
  <img src="docs/images/panel-family.jpg" alt="MyCamIsAlive Family screen showing per-person switches for Recognize me, Remember things about me and Follow me with its gaze" width="660" />
  <br/>
  <sub><i>Per-person consent switches, one tap to inspect or erase what Mochi remembers, and zero retention for guests.</i></sub>
</p>

### Several cameras, one home — and open to your own AI

Run multiple cameras in the same place as a single pet whose conversation follows you from room to room. Want a sharper desk body? Connect a **DJI Osmo Pocket 3 over USB** as webcam/microphone paired with a Tapo speaker. And if you like to tinker, MyCamIsAlive includes the full CLI and an MCP server so **Claude Code, Codex, Claude Desktop or Grok Build** can use the camera directly as its body.

---

## How it works

```mermaid
flowchart LR
    cameras["Home camera(s)<br/>Tapo C210 / C200<br/>(or Pocket 3 USB + Tapo speaker)"] <-->|"video, mic, speaker,<br/>pan & tilt (LAN)"| computer["Your home computer<br/>MyCamIsAlive + Opticnerve<br/>(vision, STT, memory, panel)"]
    phones["Family phones & tablets<br/>Home Panel (LAN HTTPS)"] <-->|"modes, timeline,<br/>games, privacy"| computer
    computer <-->|"voice / mind / MCP<br/>(your accounts or local)"| ai["The AI you choose<br/>Gemini Live, ElevenLabs/Claude,<br/>GPT, xAI, Ollama"]
```

The camera is the body; your home computer runs the local senses, face recognition, speech-to-text, memory, house map and home panel; the AI model you choose is the brain. You can swap voice or vision providers without changing your cameras, memory or setup.

---

## Choose your brains

| Role | Cloud (your own account) | Local on your machine |
| --- | --- | --- |
| **Realtime voice** | Gemini Live (`gemini-4-live`, `gemini-live-1`, `gemini-live-duplex-1`), OpenAI GPT-Live (`gpt-live-1.2`, `gpt-live-1.1`), ElevenLabs Agents (Claude, GPT, Gemini…), OpenAI Realtime, xAI | Pet behaviors, ~30 gestures and procedural voice need no AI at all |
| **Inner mind (Guardian)** | Your ChatGPT plan (`chatgpt login`), OpenAI, Anthropic, Gemini | Ollama vision models |
| **Hearing & echo control** | ElevenLabs, OpenAI, Deepgram | Whisper (CPU or NVIDIA GPU) + optional `aec-nvidia` echo/noise cleanup on Windows RTX |
| **Vision, faces & memory** | — | Always local: motion, YuNet faces, ArcFace recognition, SQLite memory & house map |

See [Brains](docs/brains.md), [Hearing](docs/hearing.md) and [Gemini voice options](docs/getting-started.md#gemini-voice-and-optional-observations) for model capabilities and configuration.

---

## Your privacy & honest notes

- **Local-first does not mean offline.** Face templates, memories and the house map stay on your computer, but the voice and mind providers you turn on receive the audio, requested images and prompts they need for their work.
- **Bystander awareness.** Unknown faces and voices are compared locally and dropped without linking visits. House panoramas (enabled by default with `--mind chatgpt`; turn off with `--no-house-scan`) and optional saved sound clips (`--keep-sounds`) can include people in view or nearby — see the [home guide](docs/home-guide.md).
- **Keep everything on your LAN.** Never expose RTSP, ONVIF, go2rtc, speech servers, Ollama or the home panel (port 8470) to the internet. Passwords and API keys are entered with hidden input and kept outside the repository.
- **Honest validation status.** Core Tapo C210/C200 camera, audio and live voice paths have been tested on real hardware. The home panel, games, Docker recipe and newer Gemini Live 1 / Duplex 1 and GPT-Live 1.2 WebRTC / `aec-nvidia` combinations have offline or synthetic validation so far and still await attended real-camera trials. In synthetic camera trials, Duplex sometimes skipped a requested camera action — check actual camera state before relying on a spoken reply. Details live in [getting started](docs/getting-started.md#gemini-voice-and-optional-observations).

---

## Get started

### What you need

- A **TP-Link Tapo C210 or C200** (the tested models) with a **Camera Account** created in the Tapo app (*Settings → Advanced Settings → Camera Account*; some firmware also requires *Third-Party Compatibility*). Other ONVIF pan-tilt cameras may look and move, but speaking through the camera works only on Tapo cameras.
- A computer or home server on the camera's local network with **Python 3.11+**, [uv](https://docs.astral.sh/uv/) and **ffmpeg 5.1+** (a Dockerfile and `compose.yaml` are also included).
- Your TP-Link account password if you want MyCamIsAlive to speak through the camera's speaker.
- Optional: your own account with a supported voice or vision provider (Gemini, ElevenLabs Agents, OpenAI, xAI) or local Ollama. You pay your providers directly.

### Install and wake it up

Install v0.1.0 from GitHub, run the guided setup and start living with your camera:

```bash
uv tool install "mycamisalive @ https://github.com/jordicor/mycamisalive/archive/refs/tags/v0.1.0.zip"
mycamisalive setup                       # guided: camera, language, persona and pet name
mycamisalive setup --hearing             # local speech recognition (Whisper)
mycamisalive secrets set GEMINI_API_KEY  # hidden input, stored outside the repo
mycamisalive doctor --live               # checks every piece and prints exact fixes
mycamisalive go2rtc install
mycamisalive go2rtc start
mycamisalive models fetch face-yunet     # small local face detector for default live mode
mycamisalive start --provider gemini
```

Prefer Docker? The [getting-started guide](docs/getting-started.md#docker-compose) includes the full Docker Compose setup.

### Pair your phone with the home panel

Once `mycamisalive start` is running, pair the owner's phone from your computer:

```bash
mycamisalive panel pair --owner YOUR_NAME
```

It prints a LAN HTTPS link, a one-use code and a QR code. Because the panel generates its own local certificate, your browser shows a self-signed warning on the first visit; continue to the address shown. After that, the home panel handles everyday modes, routines, games and family switches.

---

## Documentation

- [Getting started](docs/getting-started.md): installation, Docker Compose, home panel pairing and Gemini Live options.
- [Home guide](docs/home-guide.md) ([en español](docs/home-guide.es.md)): the full manual for living with MyCamIsAlive.
- [Hardware](docs/hardware.md): tested cameras, speakers and firmware notes.
- [Brains](docs/brains.md) & [Hearing](docs/hearing.md): voice providers, local models, wake words and echo cleanup.
- [Customizing](docs/customizing.md): personas, gestures, behaviors and sounds.

MyCamIsAlive is a small Python package pinned to Opticnerve v0.3.0. [Opticnerve](https://github.com/jordicor/opticnerve) is the open engine connecting camera eyes to AI brains, and [Jibwing](https://github.com/jordicor/jibwing-ai-cameraman-for-solo-creators) uses the same engine as an AI cameraman for solo creators. A product is a focus, not a paywall: nothing in the engine is locked away.

---

## License and contributing

MIT. Downloaded models and third-party dependencies keep their own licenses: YuNet is MIT, and the optional ArcFace `buffalo_l` recognition model is licensed for non-commercial use only (see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)). MyCamIsAlive is an independent project, not affiliated with or endorsed by TP-Link or DJI.

Bugs, ideas and stories from real homes are welcome in [issues](https://github.com/jordicor/mycamisalive/issues), and so are pull requests.

---

## Who's behind it

**An OjoCentauri lab.** OjoCentauri is the AI division of Acerting Art Inc., based in Florida. MyCamIsAlive is built by [Jordi Cor](https://jordicor.com), the creator behind Acerting Art on YouTube (433K+ subscribers, 318M+ views) and a former YouTube Certified consultant who worked with more than 30 channels, FC Barcelona among them. MyCamIsAlive and Jibwing grow from one idea: a single AI mind that can live in many camera bodies.

Follow the build and the first real demo: [YouTube](https://youtube.com/@JordiCor) · [LinkedIn](https://www.linkedin.com/in/jordicor/) · [X](https://x.com/jordicor)

More from the lab: [GranSabio](https://gransabio.jordicor.com), plus Aurvek, Axiotheon, KatariShoji and Atagia at [jordicor.com](https://jordicor.com).
