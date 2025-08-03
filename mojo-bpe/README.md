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

TODO:

to_byte_list can be simplified by

```mojo
fn simd_u8_to_string[simd_width: Int](vec: SIMD[DType.uint8, simd_width]) -> String:
    var result = String()
    result.write_bytes(vec.as_bytes())
    return result

def test_simd_u8_to_string():
    var data = SIMD[DType.uint8, 16](72, 101, 108, 108, 111, 44, 32, 87, 111, 114, 108, 100, 33, 0, 0, 0)
    var result = simd_u8_to_string(data)
    print(result)
    _= assert_equal(result, 'Hello, World!\x00\x00\x00')
```