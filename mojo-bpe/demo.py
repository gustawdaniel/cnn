# benchmark
from src.tokenizer import Tokenizer

if __name__ == "__main__":
    # build merges
    text = open('text.txt', 'r').read()
    fragment = "all the world"

    tokenizer = Tokenizer()
    tokenizer.train(text, 256 + 20, True)
    # encode

    tokens = tokenizer.encode(fragment)
    print(tokens)
    # decode
    out = tokenizer.decode(tokens)
    print(out)
