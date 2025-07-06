# Mojo BPE

Create project

```bash
pixi init mojo-bpe -c https://conda.modular.com/max-nightly/ -c conda-forge
```

from https://docs.modular.com/mojo/manual/get-started/

install modular in `mojo-bpe`

```bash
pixi add modular
```

Compile and run

```bash
pixi build mojo bpe.mojo
```

build

```bash
pixi build mojo build bpe.mojo
```

call

```bash
./bpe 
```


---

1. Building merges dict
2. Encoding 
3. Decoding