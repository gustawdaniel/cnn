from src.tokenizer import Tokenizer
import time
from random import seed, random_ui64
import os
from testing import assert_equal

def count_pair_tokens(tokens: List[UInt16]) -> Int:
    var count: Int = 0
    for t in tokens:
        if t > 256:
            count += 1
    return count

@fieldwise_init
struct Measurement(Writable):
    var text_size: Int
    var fragment_size: Int
    var merges_count: Int
    var train_time_ms: Float64
    var encode_time_ms: Float64
    var decode_time_ms: Float64
    var pair_tokens: Int
    var language: String

    fn write_to[W: Writer](self, mut writer: W):
        writer.write("text_size ", self.text_size, "\n")
        writer.write("fragment_size ", self.fragment_size, "\n")
        writer.write("merges_count ", self.merges_count, "\n")
        writer.write("train_time_ms ", self.train_time_ms, "\n")
        writer.write("encode_time_ms ", self.encode_time_ms, "\n")
        writer.write("decode_time_ms ", self.decode_time_ms, "\n")
        writer.write("pair_tokens ", self.pair_tokens, "\n")
        writer.write("language ", self.language)

def max_int(a: Int, b: Int) -> Int:
    if a > b:
        return a
    else:
        return b

def read_random_utf8_fragment(
    path: String,
    size: Int
) -> String:
    var file_size = os.path.getsize(path)

    # Read a bit more than needed (to account for UTF-8 character size)
    var buffer_size = size * 4  # max UTF-8 char = 4 bytes
    var start = random_ui64(0, max_int(0, file_size - buffer_size))

#     print("max_int", max_int(0, file_size - buffer_size))
#     print("start", start)

    with open(path, "r") as f:
        _ = f.seek(start)
        data = f.read_bytes(buffer_size)

    # Decode and trim to exact character length
    var text = String()
    var byte_list = Tokenizer._to_byte_list(data)  # List[Byte]
    text.write_bytes(byte_list)
    return text[:size]

def benchmark_tokenizer(
    selected_text: String,
    text_size: Int,
    fragment_size: Int,
    merges_count: Int,
    verbose: Bool
):
    var text = selected_text[:text_size]
    var fragment = selected_text[text_size:text_size + fragment_size]

    assert_equal(len(text), text_size, String("Text expected length {} but actually {}").format(text_size, len(text)))
    assert_equal(len(fragment), fragment_size, String("Fragment expected length {}  but actually {}").format(fragment_size, len(fragment)))

    var start_train = time.perf_counter_ns()
    tokenizer = Tokenizer()
    tokenizer.train(
        text,
        256 + merges_count,
        verbose
    )
    var end_train = time.perf_counter_ns()

    # encode
    var start_encode = time.perf_counter_ns()
    tokens = tokenizer.encode(fragment)
    var end_encode = time.perf_counter_ns()

    var pair_tokens = count_pair_tokens(tokens)
    if verbose:
        print(pair_tokens, Tokenizer._map_to_int(tokens).__str__())

    # decode
    var start_decode = time.perf_counter_ns()
    output = tokenizer.decode(tokens)
    var end_decode = time.perf_counter_ns()

    if verbose:
        print(output)

    # Convert ns to milliseconds or seconds
    def ns_to_ms(ns: Int) -> Float64:
        return  Float64(ns) / 1e6

    var language = "mojo"

    var result = Measurement(
        text_size,
        fragment_size,
        merges_count,
        ns_to_ms(end_train - start_train),
        ns_to_ms(end_encode - start_encode),
        ns_to_ms(end_decode - start_decode),
        pair_tokens,
        language
    )

    print(result)

def main():
    seed()

    var text_size = 100
    var fragment_size = 10
    var merges_count = 20

    var selected_text = read_random_utf8_fragment(
        "wikitext.txt",
        text_size + fragment_size
    )

    var verbose = False

    benchmark_tokenizer(
        selected_text,
        text_size,
        fragment_size,
        merges_count,
        verbose
    )