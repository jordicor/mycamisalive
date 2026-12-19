# Try MyCamIsAlive

MyCamIsAlive runs on your computer or server and gives a compatible camera a voice,
personality, games and optional guardian behavior. Use the CLI to set it up, then pair your phone with the home panel.

## Requirements

Use a Tapo C210/C200 with its local Camera Account enabled, a computer with Python
3.11+, [uv](https://docs.astral.sh/uv/) and ffmpeg, and the provider credentials for
the AI/voice path you choose. ONVIF cameras may support fewer controls, particularly
audio output. Start with the [hardware guide](hardware.md).

Install MyCamIsAlive v0.1.0 from GitHub and run the setup wizard.

```sh
uv tool install "mycamisalive @ https://github.com/jordicor/mycamisalive/archive/refs/tags/v0.1.0.zip"
mycamisalive setup
mycamisalive doctor
```

Setup asks for passwords with hidden input. The camera's local account and TP-Link
account serve different purposes; follow the prompts. Keep configuration outside
the repository. `OPTICNERVE_HOME` or `mycamisalive --home PATH ...` selects its data home.

To run from a checkout of the public repository, use `uv sync` and `uv run mycamisalive --version`.

## First conversation

For a Gemini voice conversation, configure your own Gemini API key and local hearing:

```sh
mycamisalive secrets set GEMINI_API_KEY
mycamisalive setup --hearing
mycamisalive go2rtc install
mycamisalive go2rtc start
mycamisalive models fetch face-yunet
mycamisalive start --provider gemini
```

The default live mode requires the small YuNet face detector. ArcFace is separate
and only needed to recognize enrolled people; review its model license before
downloading it.

`start` runs the existing `live` experience. It listens and may move or speak, so let
people nearby know before running it. You choose the pet's name and persona; existing
choices take precedence over the product defaults. The fresh MyCamIsAlive profile uses
the kawaii persona. Guardian observation is configured separately with `--mind`;
do not assume that a voice conversation has automatically enabled surveillance.
With `--mind chatgpt`, the house scan and stored panorama are on by default; use
`--no-house-scan` to disable them. Saved images can include people in view.

Face templates, maps and memory stay on your computer. Chosen providers may
receive the audio, requested pictures and prompts needed for their work. Recognition
and persistent memories respect the enrollment and consent controls. Guardian mode
reports observations; it is not a replacement for a security alarm.

All existing tools remain available, including `game`, `house`, `pet`, `realtime`,
`mcp-config`, presets and multiple-camera places. Use `mycamisalive COMMAND --help` and the
[complete home guide](home-guide.md). Advanced extras include `mycamisalive[native]` for
supported Tapo controls, `mycamisalive[chatgpt]` for the existing plan-backed integration,
`mycamisalive[webrtc]` for GPT-Live WebRTC audio and live video,
and `mycamisalive[audio-processing]` for the optional processing chain; its NVIDIA component
requires its own installed SDK. These are dependency choices, not paid feature tiers.

## The home panel

`mycamisalive start` also serves the home panel, a page for the family on your home network
(`--no-panel` leaves it off). Its modes switch every camera of the place at once, so a place
with several cameras starts them together: `mycamisalive start --place NAME`. Pair your own phone
first, from the computer:

```sh
mycamisalive panel pair --owner YOUR_NAME   # the first device; you can add your face later
```

It prints an address such as `https://192.168.1.20:8470/pair#...`, a one-use code and a
QR code, valid for ten minutes. The panel makes its own HTTPS certificate, so the first
visit from each device warns that the connection is not private; continue to that
address. Set `OPTICNERVE_PANEL_ADDRESS` to this computer's LAN address if the one it
finds is not the one your phone reaches. Later devices are paired from the owner's
panel (Settings, Devices), each for one person of the family; `mycamisalive panel devices`
and `mycamisalive panel revoke ID` list and remove them. The panel answers only addresses of
your local network: never forward its port (8470) on your router.

The owner sees and changes everything; the rest of the family sees Home, Today, Play
and their own things. Deleting a person, changing the privacy settings, saving a key
and pairing a new device ask for the owner's PIN when one is set (`mycamisalive pin set`).
How the page talks to the engine is in [the panel reference](https://github.com/jordicor/opticnerve/blob/main/docs/panel.md).
The panel and the games have been tested with simulated devices only so far.

## Gemini voice and optional observations

Gemini uses the configured model or `gemini-4-live` if none is set. Choose one
of these commands to try a different model for this run.

```sh
mycamisalive start --provider gemini --model gemini-live-1
mycamisalive start --provider gemini --model gemini-live-duplex-1
```

| Model | Conversation | `OPTICNERVE_REALTIME_THINKING` |
| --- | --- | --- |
| Gemini 4 Live | Fast turns | Empty or `minimal` |
| Gemini Live 1 | Turns in more than 70 languages | Empty or `minimal` for fast replies, or `low`, `medium`, `high` |
| Gemini Live Duplex 1 | Continuous speech, optimized for English | Empty or `medium` (default), `low`, `high` (`minimal` is rejected) |

For a single session use `mycamisalive realtime` with the same provider and model.
In `start`, speaking toward the camera or saying the pet's name opens a conversation
by default. Name detection needs local speech recognition. The home computer still
controls who can access memories and other cameras. With Duplex, spoken PINs need
local speech recognition too. Use the local keypad when available to keep the PIN
out of the room audio.

Duplex keeps listening during its replies, controls interruptions and rejects
`--no-barge-in`. The C210/C200 uses the camera speaker. A Pocket 3 in USB webcam
mode uses its own microphone and a separate Tapo speaker. Windows systems with the
required RTX hardware and SDK can use `--audio-processing aec-nvidia` with Gemini
(16 kHz) or OpenAI GPT-Live (`openai-live`, 8/16/24 kHz resampled around AEC3 + NVIDIA
denoiser). Otherwise isolate the microphone from the speaker to avoid echo. Switching
models keeps the saved audio settings.

For OpenAI's full-duplex voice (`gpt-live-1.2` by default; `gpt-live-1.1` remains
available via `--model`), configure `OPENAI_API_KEY` (`mycamisalive secrets set OPENAI_API_KEY`).
Add `--speech-eagerness low|medium|high` to adjust how readily it replies during pauses.
With the `webrtc` extra installed in the same environment (`mycamisalive[webrtc]` with
`uv tool install`, or `uv sync --inexact --extra webrtc` from a source checkout),
`--transport webrtc --proactive-vision` shares live H.264 video directly with `gpt-live-1.2`
while keeping backend tools, privacy and owner-PIN checks:

```sh
mycamisalive start --provider openai-live --transport webrtc --proactive-vision
```

Add `--vision on-demand --proactive-vision` to let compatible Gemini Live models — or
`openai-live` `gpt-live-1.2` over `--transport webrtc` — offer observations
from up to one current-camera frame per second during an open conversation.
This option requires image sharing and is incompatible with `--mute` and
`--discreet`. It leaves Guardian and other cameras alone. Sharing pauses during
tool work, replies to requested pictures (on Gemini Live) and PIN prompts. Both Duplex and
GPT-Live 1.2 (WebRTC) can keep observing while speaking. Turn off image sharing to pause
observations. Silence alone does not end an active observation session. Session and daily
limits still apply. Periodic images, live video and extra replies can increase costs.

**Check the camera state before relying on a spoken answer.** In three synthetic
Duplex camera trials, the model skipped the requested action. The provider accepted
an initial image, but the trials did not confirm an opening greeting or a requested
camera result followed by its image. Live 1, Duplex and GPT-Live 1.2 WebSocket/WebRTC
video probes used synthetic inputs. Camera acoustics (including GPT-Live + `aec-nvidia`)
and physical recording behavior still need device trials. The C210 trial with Gemini 4 Live
is also pending.

## Docker Compose

Build the image from this repository with Docker Compose on a Linux container runtime. It has not been validated against a physical camera in Docker.

```sh
echo TZ=Europe/Madrid >> .env   # your time zone; Compose refuses to start without it
echo OPTICNERVE_PANEL_ADDRESS=192.168.1.20 >> .env   # this computer's LAN address, for the home panel
docker compose build
docker compose run --rm mycamisalive setup
docker compose run --rm mycamisalive setup --hearing
docker compose run --rm mycamisalive secrets set GEMINI_API_KEY
docker compose run --rm mycamisalive models fetch face-yunet
docker compose run --rm mycamisalive panel pair --owner YOUR_NAME
docker compose up -d
```

State is retained in `./data`, which is ignored by Git, together with the Whisper
model that `setup --hearing` downloads. The container uses the file
secret store; do not select an unavailable desktop keyring inside it. A command that plays
through the camera speaker (`start`, `sound`, `say`, `game red-light`...) first installs
the pinned go2rtc binary into that data volume if needed and starts the local relay,
which it stops when it ends; `start --mute` and dry runs leave it off. If `OPTICNERVE_GO2RTC_BIN` selects an existing binary,
the entry point uses it without trying to install another copy. Global options such
as `--camera` and `--home` apply to both relay preparation and the command.
It publishes one port, the home panel's (8470), only on the LAN address in `.env`;
the camera and AI connections are outbound. Ctrl-C stops the container; `stop_signal: SIGINT` lets the normal CLI
cleanup run. To keep MyCamIsAlive running on its own, start it with `docker compose up -d`:
Docker starts it again after a crash or a reboot of the computer (`restart: unless-stopped`)
until you stop it with `docker compose stop`. A configuration mistake makes it start again
too, waiting longer each time: `docker compose logs mycamisalive` shows what to fix.

The default Docker bridge network does not put the container on your physical LAN's
multicast segment. Enter the camera's IP manually during setup; automatic ONVIF
discovery is not expected to work through this network configuration.

Native USB/Windows Pocket controls are separate from this Linux container path. Use
the native installation for those. Do not expose camera protocols or the relay to
the Internet to make Docker connectivity work.
