"""Streaks Into Passport Stamps: write the AgentQuest one-sentence entry to entry.txt."""
import os
from pathlib import Path

ENTRY = "Turn every 7-day check-in streak into a mintable passport stamp that unlocks a friend-invite badge, so daily check-ins visibly grow both collections and the community."

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
