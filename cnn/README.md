# Comparison of CNN and Linear

Check cuda version

```bash
nvcc --version
```

https://pytorch.org/get-started/locally/

```bash
pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128
```

Get shakes pare

```bash
wget https://raw.githubusercontent.com/karpathy/makemore/refs/heads/master/names.txt
wget https://raw.githubusercontent.com/karpathy/char-rnn/refs/heads/master/data/tinyshakespeare/input.txt
```

Bigram: raw example loss: `2.481260061264038`

```text
real    0m25.392s
user    5m49.408s
sys     0m4.958s
```