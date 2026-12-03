# Alarm Clock's Funniest Excuse — revision 3.
#
# Revision 3 drops the r2 calendar gag, which scored below v1: "it lied"
# was a flat ending with no escalation, and Saturday-versus-Monday is a
# crowded joke. The v1 daylight-saving line at least had a sharp voice.
# R3 takes a new conceit: the snooze button is corrupt, taking bribes
# from the owner's dreams, and the alarm itself is the whistle. Freshness
# checked against all 2,902 field titles: "bribes" and "whistleblower"
# score 0 hits. Gate for this bounty is 1-100 characters.

import os

LINE = "The snooze button has been taking bribes from your dreams since March. I'm the whistle. I rang."

MAX_CHARS = 100


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-100 characters"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == text, "entry must round-trip as UTF-8"
    assert len(raw) == len(text.encode("utf-8")), "no extra bytes written"


if __name__ == "__main__":
    main()
