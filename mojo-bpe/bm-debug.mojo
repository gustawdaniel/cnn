fn benchmark_tokenizer(
    text_size: Int,
    mut res_file: FileHandle
):
    print(text_size)

def main():
    var res_file = open("results.ndjson", "w")
    var text_sizes = [64, 128, 256, 512, 1024]
    print("text_sizes", text_sizes.__str__())
    for text_size in text_sizes:
        benchmark_tokenizer(
            text_size,
            res_file
        )