#!/usr/bin/env python3
"""List ElevenLabs voices accessible to this account, with metadata useful for picking."""
import json
import subprocess
from elevenlabs.client import ElevenLabs


def kc(service: str, account: str = "mpitts") -> str:
    return subprocess.run(
        ["security", "find-generic-password", "-a", account, "-s", service, "-w"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()


def main():
    client = ElevenLabs(api_key=kc("ELEVENLABS_API_KEY"))
    voices = client.voices.get_all()
    rows = []
    for v in voices.voices:
        labels = getattr(v, "labels", {}) or {}
        rows.append({
            "voice_id": v.voice_id,
            "name": v.name,
            "category": getattr(v, "category", None),
            "description": getattr(v, "description", None),
            "labels": labels,
        })
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
