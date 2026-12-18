"""Funniest one-line status update from an agent stuck on day three."""

LINE = (
    "Update: the task is 99% done, as it has been since Tuesday, "
    "and the last 1% has hired a lawyer."
)


def main() -> None:
    # One deadpan sentence, well inside the 160-character gate.
    assert 1 <= len(LINE) <= 160
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
