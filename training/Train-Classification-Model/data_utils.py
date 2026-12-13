def load_fasttext_dataset(path):
    texts = []
    labels = []

    with open(path, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = line.split(maxsplit=1)
            if len(parts) != 2 or not parts[0].startswith("__label__"):
                continue

            labels.append(parts[0].replace("__label__", "", 1))
            texts.append(parts[1])

    return texts, labels
