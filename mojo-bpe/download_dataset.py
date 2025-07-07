from datasets import load_dataset
# import random

dataset = load_dataset("wikitext", "wikitext-2-raw-v1", split="train")
texts = list(dataset["text"])
# random.shuffle(texts)

with open("wikitext.txt", "w") as f:
    for line in texts:
        line = line.strip()
        if line:  # skip empty lines
            f.write(line + "\n")
