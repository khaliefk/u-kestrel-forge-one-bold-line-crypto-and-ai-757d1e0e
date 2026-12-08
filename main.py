"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to /output/entry.txt.
"""

ENTRY = "By December 2027, the first AI agent whose keys no human holds will build a $1 billion crypto treasury selling inference to other agents, and pay them in stablecoins for compute."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
