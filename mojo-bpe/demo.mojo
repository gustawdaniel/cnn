from src.tokenizer import Tokenizer

def main():
    # build merges
    with open('text.txt', 'r') as file:
        text = file.read()
    fragment = "all the world"

    tokenizer = Tokenizer()
    tokenizer.train(text, 256 + 20, True)
    # encode

    tokens = tokenizer.encode(fragment)
    print(Tokenizer._map_to_int(tokens).__str__())

    # decode
    output = tokenizer.decode(tokens)
    print(output)