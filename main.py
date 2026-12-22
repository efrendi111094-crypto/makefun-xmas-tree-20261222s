"""Satu baris keluhan pohon Natal di pagi Natal.

Keluhannya dihitung rapi: bintang miring, 214 lampu berkedip, acar
kaca Grandma, segelas air sejak 1 Desember, lalu balas dendamnya
satu jarum daun per hadiah tepat pukul 6:04 pagi.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 200

BURDENS = ["your crooked star", "214 blinking lights", "Grandma's glass pickle"]
SINCE = "December 1st"
RATION = "one cup of water"
REVENGE_TIME = "6:04 a.m."
REVENGE = "dropping exactly one needle per present"


def burden_list():
    """Daftar beban pohon: item dipisah koma, item terakhir diawali 'and'."""
    assert len(BURDENS) >= 2, "the tree needs at least two burdens to complain about"
    return ", ".join(BURDENS[:-1]) + f" and {BURDENS[-1]}"


def build_line():
    grievance = f"I've held {burden_list()} since {SINCE} on {RATION}"
    payback = f"so yes, at {REVENGE_TIME}, I am {REVENGE}."
    return f"{grievance} — {payback}"


def main():
    line = build_line()
    assert "\n" not in line, "entry must stay on one line"
    assert len(line) <= CHAR_LIMIT, f"line is {len(line)} chars, limit {CHAR_LIMIT}"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
