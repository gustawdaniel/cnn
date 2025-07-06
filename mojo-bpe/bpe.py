text = open('text.txt', 'r').read()

tokens: bytes = text.encode("utf-8") # raw bytes

print(tokens[:20])

tokens = list(map(int, tokens)) # convert to a list of integers in range 0..255 for convenience
print(tokens[:20])


def get_stats(ids):
    counts = {}
    for pair in zip(ids, ids[1:]):
        counts[pair] = counts.get(pair, 0) + 1
    return counts

ids = [1,2,1,1,3,1,2,1,4,1,2,4,1,2]

print(get_stats(ids))

def merge(ids, pair, idx):
  newids = []
  i = 0
  while i < len(ids):
    if i < len(ids) - 1 and ids[i] == pair[0] and ids[i+1] == pair[1]:
      newids.append(idx)
      i += 2
    else:
      newids.append(ids[i])
      i += 1
  return newids

print(ids)
print(merge(ids, (1,2), 5))


# ---
vocab_size = 276 # the desired final vocabulary size
num_merges = vocab_size - 256
ids = list(tokens) # copy so we don't destroy the original list

merges = {} # (int, int) -> int
for i in range(num_merges):
  stats = get_stats(ids)
  pair = max(stats, key=stats.get)
  idx = 256 + i
  print(f"merging {pair} into a new token {idx}")
  ids = merge(ids, pair, idx)
  merges[pair] = idx



vocab = {idx: bytes([idx]) for idx in range(256)}
for (p0, p1), idx in merges.items():
    vocab[idx] = vocab[p0] + vocab[p1]

for (k, v) in vocab.items():
    print(f"[{k}]: {v}")

def decode(ids):
  # given ids (list of integers), return Python string
  tokens = b"".join(vocab[idx] for idx in ids)
  text = tokens.decode("utf-8", errors="replace")
  return text

def encode(text):
  # given a string, return list of integers (the tokens)
  tokens = list(text.encode("utf-8"))
  while len(tokens) >= 2:
    stats = get_stats(tokens)
    print(stats)
    pair = min(stats, key=lambda p: merges.get(p, float("inf")))
    print(merges)
    print(pair)
    if pair not in merges:
      break # nothing else can be merged
    idx = merges[pair]
    tokens = merge(tokens, pair, idx)
  return tokens


def main():
    enc = encode("al the world al")
    print(enc)
    print(decode(enc))

main()