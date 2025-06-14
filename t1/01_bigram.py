import os
import torch
from torch import nn
import torch.nn.functional as F

file_dir = os.path.dirname(__file__)
text = open(file_dir + '/../input.txt').read()

chars = sorted(list(set(text)))
vocab_size = len(chars)
stoi = {s:i for i,s in enumerate(chars)}
itos = {i:s for i,s in enumerate(chars)}

encode = lambda s: [stoi[ch] for ch in s]
decode = lambda i: ''.join([itos[ix] for ix in i])

data = torch.tensor(encode(text))
n = int(0.9 * len(data))
# 5 min

train_data = data[:n]
test_data = data[n:]

block_size = 8
batch_size = 4

def get_batch(split):
    d = train_data if split == 'train' else test_data
    idx = torch.randint(0, len(d) - block_size, (batch_size, ))
    x = torch.stack([d[t  :t+block_size] for t in idx])
    y = torch.stack([d[t+1:t+block_size+1] for t in idx])
    return x, y

class BigramLanguageModel(nn.Module):
    def __init__(self, vocab_size):
        super().__init__()
        self.embedding_table = nn.Embedding(vocab_size, vocab_size)

    def forward(self, idx, targets = None):
        logits = self.embedding_table(idx)

        if targets is None:
            loss = None
        else:
            B, T, C = logits.shape
            logits = logits.view(-1, C)
            targets = targets.view(-1)
            loss = F.cross_entropy(logits, targets)

        return logits, loss

# 10 min

    def generate(self, idx, max_tokens):
        for _ in range(max_tokens):
            logits, loss = self(idx)
            logits = logits[:,-1,:]
            probs = F.softmax(logits, dim=-1)
            next_idx = torch.multinomial(probs, 1)
            idx = torch.cat([idx, next_idx], dim=1)

        return idx

m = BigramLanguageModel(vocab_size)

idx = torch.zeros((1, 1), dtype=torch.long)
print(decode(m.generate(idx, 300)[0].tolist()))

optim = torch.optim.AdamW(m.parameters(), lr=1e-3)

for _ in range(50000):
    xb, yb = get_batch('train')
    logits, loss = m(xb, yb)
    optim.zero_grad(set_to_none=True)
    loss.backward()
    optim.step()

print('-' * 100 + '\n')

print(loss.item())

print('-' * 100 + '\n')

print(decode(m.generate(idx, 300)[0].tolist()))