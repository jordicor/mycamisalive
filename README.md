# MyCamIsAlive

**Your camera already sees your home. Give it a personality.**

[Leer en español](README.es.md)

Your pan-tilt camera watches the living room all day and does nothing with what it sees. MyCamIsAlive gives it a personality: a small character that turns to whoever calls it. It chats, plays, keeps an eye on the house and gets to know its people, if they want it to.

MyCamIsAlive is free and open source under the MIT license. It runs on a computer in your home with AI accounts in your name. There's no product subscription, no ads and no MyCamIsAlive cloud.

> **Real demo coming.** The first video will show a real camera turning toward the person who calls it, answering, playing and keeping watch. It will contain no generated footage, and this space stays empty until it's filmed.

## Sound familiar?

- **You get home and wonder what happened while you were out.** “Anything happen today?” MyCamIsAlive tells you what it noticed: a loud noise in the afternoon, the lamp left on, someone in view at 3:12 p.m. It does not build identities or memories about strangers across visits.
- **The kids want a game and you're out of ideas.** Start red light, green light from the CLI and the camera becomes the referee: it turns, calls the lights and watches who moves. It plays statues too.
- **A quiet evening, a bit of company.** Say its name from the sofa and it turns to look at you. It chats and remembers what you choose to tell it. Personal memories stay on your computer and are shared only with that person and the owner; household and pet memories can be shared within their place.

## What it does

- **Looks, listens and talks.** Responds when called, looks for a face, turns toward it and talks through the voice provider you choose.
- **Has body language.** Gestures, expressions, persona packs and procedural sounds give it character beyond words.
- **Guards the house.** Notices the light, the dawn, loud noises or a lamp left on, and tells its people from strangers. It's a watchful companion, not a replacement for an alarm system.
- **Plays.** Pet behaviors, plus games such as red light, green light and statues: ask the pet to play, or start one from the home panel.
- **Notices while you talk.** Optional Gemini 4 Live proactive vision can offer a useful observation without waiting for another question. It shares periodic camera images only during an open conversation; image sharing can be switched off. Implemented and tested with simulated devices; live Gemini 4 acceptance is pending.
- **Knows the house.** Keeps a map with named places, so “look at the door” means something. Guardian mode with `--mind chatgpt` saves a house panorama by default; use `--no-house-scan` to disable that scan.
- **Knows its people, with consent.** People enroll themselves to be recognized. Everyone can see and delete what MyCamIsAlive keeps about them. Each capability can be switched off per person, per place or for everyone, and what's said in one place stays there.
- **Many cameras, one place.** Several cameras in the same place run together as one pet.
- **A home panel for the family.** A page on your home network, for phones, tablets and laptops: what the pet is doing now and its live picture, Companion, Guardian and Privacy modes, a weekly routine, the day at home, games, the family and their switches, and the settings. Each device is paired once; the owner sees everything, the rest of the family their own things.
- **Open to tinkerers.** A CLI and an MCP server let your own AI assistant use the camera as its body.

You install and start MyCamIsAlive from the command line; after that the home panel covers everyday use. Some newer feature combinations have only offline tests or short device probes so far. The [docs](docs/) explain exactly how each part was validated.

Guardian observation is enabled separately with `--mind`. The home panel and the games have so far been tested with simulated devices only, not yet on a real camera.

## Your privacy

Face templates, memories and the house map stay on your computer. Local-first doesn't mean offline: the voice and brain providers you choose receive the audio, images and prompts they need for their work. Unknown biometric references are compared locally and discarded, without linking visits. House panoramas (enabled by default with `--mind chatgpt`) and optional saved sound clips can include bystanders; review the [home guide](docs/home-guide.md).

## Try it

**What you need**

- A TP-Link Tapo C210 or C200, the tested models. Other ONVIF pan-tilt cameras may be able to look and move, but support varies by model. Speaking through the camera works only on Tapo cameras.
- A camera account created in the Tapo app (Settings → Advanced Settings → Camera Account). Some firmware also needs Third-Party Compatibility turned on.
- A computer or home server on the camera's local network, with Python 3.11+, [uv](https://docs.astral.sh/uv/) and ffmpeg 5.1+. A Dockerfile and `compose.yaml` are included.
- Your TP-Link account password, if you want MyCamIsAlive to speak through the camera.
- For conversation, your own account with a supported voice provider: ElevenLabs Agents, Gemini, OpenAI or xAI. Speech recognition can also run locally, on a CPU or an NVIDIA GPU.

You pay your providers directly. Keep everything on your local network: never expose the camera streams or MyCamIsAlive's services to the internet.

**Install**

The [getting-started guide](docs/getting-started.md) covers setup and Docker. To install v0.1.0 from GitHub:

```bash
uv tool install "mycamisalive @ https://github.com/jordicor/mycamisalive/archive/refs/tags/v0.1.0.zip"
mycamisalive setup          # guided: camera, language, persona and pet name
mycamisalive setup --hearing
mycamisalive secrets set GEMINI_API_KEY
mycamisalive doctor --live  # every check, with a fix for anything missing
mycamisalive go2rtc install
mycamisalive go2rtc start
mycamisalive models fetch face-yunet  # required for the default face-aware live mode
mycamisalive start --provider gemini
```

`setup` and `secrets set` ask for passwords and keys with hidden input. Never paste them into a chat or into code.

Then pair your phone with the home panel: `mycamisalive panel pair --owner YOUR_NAME` shows a QR code and an address on your home network. The first visit from each device warns that the connection is not private, because the panel makes its own certificate; continue to the address shown.

## Documentation

- [Getting started](docs/getting-started.md): installation, Docker, camera and providers.
- [Home guide](docs/home-guide.md) ([en español](docs/home-guide.es.md)): the full manual for living with MyCamIsAlive.

MyCamIsAlive is a small Python package pinned to Opticnerve v0.3.0. [Opticnerve](https://github.com/jordicor/opticnerve) is the open engine that connects camera eyes to AI brains. [Jibwing](https://github.com/jordicor/jibwing-ai-cameraman-for-solo-creators) uses the same engine as a filming colleague. A product is a focus, not a paywall: the full home capability stays available on any compatible camera.

## License and contributing

MIT. Models and third-party dependencies may carry their own licenses, linked from the technical docs. MyCamIsAlive is an independent project, not affiliated with TP-Link.

Bugs, ideas and stories from real homes are welcome in [issues](https://github.com/jordicor/mycamisalive/issues), and so are pull requests.

## Who's behind it

**An OjoCentauri lab.** OjoCentauri is the AI division of Acerting Art Inc., based in Florida. MyCamIsAlive is built by [Jordi Cor](https://jordicor.com), the creator behind Acerting Art. He's also a former YouTube Certified consultant who worked with more than 30 channels, FC Barcelona among them. MyCamIsAlive and Jibwing grow from one idea: a single AI mind that can live in many camera bodies.

Follow the build and the first real demo: [YouTube](https://youtube.com/@JordiCor) · [LinkedIn](https://www.linkedin.com/in/jordicor/) · [X](https://x.com/jordicor)

More from the lab: [GranSabio](https://gransabio.jordicor.com), plus Aurvek, Axiotheon, KatariShoji and Atagia at [jordicor.com](https://jordicor.com).
