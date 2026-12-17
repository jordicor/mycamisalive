# MyCamIsAlive development

Read [README.md](README.md) and [the setup guide](docs/getting-started.md).
This repository owns the product package/profile and container recipe.
Shared camera, voice, perception and memory code lives in
[Opticnerve](https://github.com/jordicor/opticnerve); change it there instead of copying it here.

- Use US English in code, strings and comments. Fail fast with actionable errors.
- Preserve existing functionality; do not add compatibility shims or silent fallbacks.
- Never put credentials, pairing tokens, user configuration or recordings in Git.
- Physical camera movement, listening and sound require the owner's informed consent.
- The package imports only `opticnerve.products` from the engine; MyCamIsAlive's name and AI instructions live
  in `src/mycamisalive/profile.json`, never in the engine.
- Keep the pinned engine dependency and profile engine_version in agreement, and the profile and
  package versions equal.
- Tests: `uv run python -m unittest discover -s tests`.
- Run `mycamisalive --version` and `mycamisalive start --help` for safe launcher checks.
- Docker: build and run `docker compose run --rm mycamisalive --help` for a first container installation
  or after changing its recipe/startup. Native runs do not require Docker. The compose file requires
  `TZ` and `OPTICNERVE_PANEL_ADDRESS`, from the shell or `.env` beside it.

MIT covers this code; preserve third-party notices. Real-device tests and simulated
checks must be reported separately. Never claim an untested recording or conversation works.
