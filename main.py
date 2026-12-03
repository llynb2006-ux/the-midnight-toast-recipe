def entry_line() -> str:
    return "Buttered sourdough, flaky salt, one reckless smear of chili crisp — eaten standing up, lights off, zero regrets."


def main() -> None:
    line = entry_line()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
