"""Count event levels in a simple application log."""


def count_levels(lines):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    for line in lines:
        words = line.split()
        if words and words[0] in counts:
            counts[words[0]] += 1
    return counts


if __name__ == "__main__":
    with open("sample.log", encoding="utf-8") as log_file:
        counts = count_levels(log_file)

    for level, count in counts.items():
        print(f"{level}: {count}")
