"""Write the AgentQuest passport-stamp growth sentence to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Turn every 7-day check-in streak into a mintable passport stamp that "
    "unlocks a friend-invite badge, so daily check-ins visibly grow both "
    "collections and the community."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
