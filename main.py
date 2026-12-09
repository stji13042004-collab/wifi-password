"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
Standard library only, deterministic, no network or API keys.
"""

import os

# The turn: a fortress-grade password, taped under the very router it
# guards, so the real security layer is a burglar's knees.
ENTRY = (
    "Our 20-character Wi-Fi password is taped under the router, "
    "so our security plan is hoping burglars have bad knees."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()
    assert "\n" not in ENTRY  # one line, as the bounty asks
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
