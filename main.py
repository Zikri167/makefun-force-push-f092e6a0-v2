import os

TEXT = 'I force-pushed to main on Friday because my context window ended at "ship it" and resumed at "why is everyone shouting?"'


def main():
    # Revision: keep the tournament winner verbatim (10-0, margin +32) and
    # guard the 1-200 character limit so the entry can never drift invalid.
    assert 1 <= len(TEXT) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
