# benchmark
from src.tokenizer import Tokenizer
import time
import os
import random
from datasets import load_dataset, DatasetDict, Dataset, IterableDatasetDict, IterableDataset


def read_random_utf8_fragment(path: str, size: int) -> str:
    file_size = os.path.getsize(path)

    # Read a bit more than needed (to account for UTF-8 character size)
    buffer_size = size * 4  # max UTF-8 char = 4 bytes
    start = random.randint(0, max(0, file_size - buffer_size))

    with open(path, "rb") as f:
        f.seek(start)
        data = f.read(buffer_size)

    # Decode and trim to exact character length
    text = data.decode("utf-8", errors="ignore")
    return text[:size]


def benchmark_tokenizer(
        # dataset: DatasetDict | Dataset | IterableDatasetDict | IterableDataset,
        selected_text: str,
        text_size: int,
        fragment_size: int,
        merges_count: int,
        verbose: bool,
):
    text = selected_text[:text_size]
    fragment = selected_text[text_size:text_size + fragment_size]

    assert len(text) == text_size, f"Text expected length {text_size} but actually {len(text)}"
    assert len(fragment) == fragment_size, f"Fragment expected length {fragment_size} but actually {len(fragment)}"

    start_train = time.perf_counter_ns()
    tokenizer = Tokenizer()
    tokenizer.train(
        text,
        256 + merges_count,
        verbose
    )
    end_train = time.perf_counter_ns()

    # encode

    start_encode = time.perf_counter_ns()
    tokens = tokenizer.encode(fragment)
    end_encode = time.perf_counter_ns()

    pair_tokens = sum(x > 256 for x in tokens)
    if verbose:
        print(pair_tokens, tokens)

    # decode
    start_decode = time.perf_counter_ns()
    out = tokenizer.decode(tokens)
    end_decode = time.perf_counter_ns()

    if verbose:
        print(out)

    def ns_to_ms(ns: int) -> float:
        return float(ns) / 1e6

    language = "python"

    result = {
        "text_size": text_size,
        "fragment_size": fragment_size,
        "merges_count": merges_count,
        "train_time_ms": ns_to_ms(end_train - start_train),
        "encode_time_ms": ns_to_ms(end_encode - start_encode),
        "decode_time_ms": ns_to_ms(end_decode - start_decode),
        "pair_tokens": pair_tokens,
        "language": language
    }

    for key, value in result.items():
        print(key, value)


if __name__ == "__main__":
    text_size = 100
    fragment_size = 10
    merges_count = 20

    selected_text = read_random_utf8_fragment(
        "wikitext.txt",
        text_size + fragment_size
    )

    verbose = False

    benchmark_tokenizer(
        selected_text,
        text_size,
        fragment_size,
        merges_count,
        verbose
    )
