from pathlib import Path


TAGLINE = "Nightshift totals real x402 agent payments on-chain. Errors fixed in plain sight."
LINE_SEPARATORS = "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"


def main():
    if not TAGLINE.strip() or not 1 <= len(TAGLINE) <= 100:
        raise ValueError("Tagline must contain 1 to 100 nonblank characters")
    if any(separator in TAGLINE for separator in LINE_SEPARATORS):
        raise ValueError("Tagline must be a single line")
    if len(TAGLINE.split()) >= 15:
        raise ValueError("Tagline must have fewer than fifteen words")
    payload = TAGLINE.encode("utf-8")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    written = destination.write_bytes(payload)
    if written != len(payload):
        raise OSError("Incomplete tagline write")
    if destination.read_bytes() != payload:
        raise OSError("Written bytes do not match the tagline")


if __name__ == "__main__":
    main()
