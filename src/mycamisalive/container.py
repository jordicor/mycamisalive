"""MyCamIsAlive's entry point in its container image; Opticnerve starts the relay a session there needs."""

from pathlib import Path


def main(argv=None) -> int:
    from opticnerve.products import run

    return run(Path(__file__).with_name("profile.json"), argv, container=True)


if __name__ == "__main__":
    raise SystemExit(main())
