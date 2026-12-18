"""Print one funny sentence about opening the fridge at midnight."""


def main() -> None:
    line = (
        "I opened the fridge at midnight for water and stayed for a "
        "negotiation with leftover cake that ended, as all such talks "
        "do, with me holding a fork."
    )
    assert len(line) <= 280
    print(line)


if __name__ == "__main__":
    main()
