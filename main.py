from pathlib import Path

SETUP_CLAUSE = "I opened 47 tabs to fix one typo because each tab was a clue"
ESCALATION_CLAUSE = (
    "and by tab 31 the typo had hired a lawyer and the browser was testifying against me."
)

ENTRY_TEXT = ", ".join((SETUP_CLAUSE, ESCALATION_CLAUSE))

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
