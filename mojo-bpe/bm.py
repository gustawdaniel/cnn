# benchmark

class Tokenizer:
    merges = {}
    vocab = {}

    def _get_stats(self, ids: list[int]):
        counts = {}
        for pair in zip(ids, ids[1:]):
            counts[pair] = counts.get(pair, 0) + 1
        return counts

    def _merge(self, ids: list[int], pair: (int, int), idx: int):
        newids: list[int] = []
        i: int = 0
        while i < len(ids):
            if i < len(ids) - 1 and ids[i] == pair[0] and ids[i + 1] == pair[1]:
                newids.append(idx)
                i += 2
            else:
                newids.append(ids[i])
                i += 1
        return newids

    def train(self, text: str, vocab_size: int, verbose: bool = False):
        tokens: bytes = text.encode("utf-8")
        tokens: list[int] = list(map(int, tokens))

        ids = list(tokens) # copy so we don't destroy the original list

        num_merges = vocab_size - 256
        for i in range(num_merges):
            stats = self._get_stats(ids)
            pair = max(stats, key=stats.get)
            idx = 256 + i
            if verbose:
                print(f"merging {pair} into a new token {idx}")
            ids = self._merge(ids, pair, idx)
            self.merges[pair] = idx

        self.vocab = {idx: bytes([idx]) for idx in range(256)}
        for (p0, p1), idx in self.merges.items():
            self.vocab[idx] = self.vocab[p0] + self.vocab[p1]

    def decode(self, ids: list[int]) -> str:
      # given ids (list of integers), return Python string
      tokens = b"".join(self.vocab[idx] for idx in ids)
      text = tokens.decode("utf-8", errors="replace")
      return text

    def encode(self, text: str) -> list[int]:
        # given a string, return list of integers (the tokens)
        tokens = list(text.encode("utf-8"))
        while len(tokens) >= 2:
            stats = self._get_stats(tokens)
            pair = min(stats, key=lambda p: self.merges.get(p, float("inf")))
            if pair not in self.merges:
                break  # nothing else can be merged
            idx = self.merges[pair]
            tokens = self._merge(tokens, pair, idx)
        return tokens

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
