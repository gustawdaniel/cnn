# benchmark
from src.tokenizer import Tokenizer
import time
import os
import random
from pymongo import MongoClient

def read_random_utf8_fragment(path: str, size: int) -> str:
    file_size = os.path.getsize(path)
    buffer_size = size * 4
    start = random.randint(0, max(0, file_size - buffer_size))

    with open(path, "rb") as f:
        f.seek(start)
        data = f.read(buffer_size)

    text = data.decode("utf-8", errors="ignore")
    return text[:size]


def benchmark_tokenizer(
        selected_text: str,
        text_size: int,
        fragment_size: int,
        merges_count: int,
        verbose: bool,
        mongo_collection=None
):
    text = selected_text[:text_size]
    fragment = selected_text[text_size:text_size + fragment_size]

    assert len(text) == text_size, f"Text expected length {text_size} but actually {len(text)}"
    assert len(fragment) == fragment_size, f"Fragment expected length {fragment_size} but actually {len(fragment)}"

    start_train = time.perf_counter_ns()
    tokenizer = Tokenizer()
    tokenizer.train(text, 256 + merges_count, verbose)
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

    # Save to MongoDB if available
    if mongo_collection is not None:
        mongo_collection.insert_one(result)
        if verbose:
            print("Saved to MongoDB")


def generate_denser_text_sizes():
    base = [2**i for i in range(5, 14)]  # 32 to 8192
    extra = [int(1.5 * 2**i) for i in range(5, 13)]  # 48, 96, ...
    return sorted(set(base + extra))

def generate_denser_fragment_sizes():
    base = [2**i for i in range(1, 11)]  # 2 to 512
    extra = [int(1.5 * 2**i) for i in range(1, 10)]   # 3, 6, 12, ...
    return sorted(set(base + extra))

def generate_denser_merges_counts():
    return generate_denser_fragment_sizes()  # same logic



if __name__ == "__main__":
    # MongoDB setup
    mongo_uri = "mongodb://localhost:27017/"
    mongo_db = "benchmarks"
    mongo_col = "tokenizer_results"

    client = MongoClient(mongo_uri)
    db = client[mongo_db]
    collection = db[mongo_col]

    # Exponential ranges
    # text_sizes = [64, 128, 256, 512, 1024]
    # fragment_sizes = [4, 8, 16, 32, 64]
    # merges_counts = [4, 8, 16, 32, 64, 128]

    # text_sizes = [32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2048, 4096]
    # fragment_sizes = [2, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 256]
    # merges_counts = [2, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256]

    # text_sizes = generate_denser_text_sizes()
    # fragment_sizes = generate_denser_fragment_sizes()
    # merges_counts = generate_denser_merges_counts()

    text_sizes = [32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2048, 3072, 4096, 6144, 8192]
    fragment_sizes = [2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]
    # fragment_sizes = [1024]
    merges_counts = [2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512]

    print("text_sizes", text_sizes)
    print("fragment_sizes", fragment_sizes)
    print("merges_counts", merges_counts)
    # exit(0)

    # text_size = 64
    # fragment_size = 4
    # merges_count = 64

    for text_size in text_sizes:
        for fragment_size in fragment_sizes:
            if fragment_size > text_size // 2:
                continue

            for merges_count in merges_counts:
                # if merges_count >= text_size:
                #     continue

                selected_text = read_random_utf8_fragment("wikitext.txt", text_size + fragment_size)

                benchmark_tokenizer(
                    selected_text,
                    text_size,
                    fragment_size,
                    merges_count,
                    verbose=False,
                    mongo_collection=collection
                )
