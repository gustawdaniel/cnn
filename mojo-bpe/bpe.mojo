from hashlib.hasher import Hasher

struct VocabManager:
    @staticmethod
    @always_inline("nodebug")
    fn text_to_bytes(text: String) -> List[Int]:
        var ids = List[Int](capacity=len(text))
        for i in range(len(text)):
            ids.append(ord(text[i]))
        return ids

fn string_to_utf8_bytes(text: String) -> List[UInt16]:
    var byte_list = List[UInt16]()
    var raw = text.as_bytes()
    for b in raw:
#         // convert signed byte to unsigned
        var ub: UInt16 = UInt16(b)
        byte_list.append(ub)
    return byte_list

fn map_to_int(items: List[UInt16]) -> List[Int]:
    var result = List[Int]()
    for item in items:
        result.append(Int(item))
    return result


fn map_to_uint8(items: List[SIMD[DType.uint8, 1]]) -> List[UInt8]:
    var result = List[UInt8]()
    for item in items:
        result.append(UInt8(item))
    return result


fn get_max_pair(stats: Dict[UInt16Pair, Int]) -> Optional[UInt16Pair]:
    var max_count = 0
    var max_pair: Optional[UInt16Pair] = None

    for e in stats.items():
        if e.value > max_count:
            max_count = e.value
            max_pair = e.key

    return max_pair

@fieldwise_init
struct UInt16Pair(Copyable, Movable, Hashable, EqualityComparable, Writable):
    var a: UInt16
    var b: UInt16

    fn __eq__(self, other: Self) -> Bool:
        return self.a == other.a and self.b == other.b

    fn __ne__(self, other: Self) -> Bool:
        return self.a != other.a or self.b != other.b

    fn __is__(self, other: NoneType) -> Bool:
        return False

    fn __hash__[H: Hasher](self, mut hasher: H):
        hasher.update(self.a)
        hasher.update(self.b)

    fn write_to[W: Writer](self, mut writer: W):
        var string = "Pair"
        # Write a single `Span[Byte]`:
        writer.write_bytes(string.as_bytes())
        # Pass multiple args that can be converted to a `Span[Byte]`:
        writer.write("(", self.a, ", ", self.b, ")")

fn bytes_repr(bytes: List[UInt8]) -> String:
    var s = String("b'")
    for b in bytes:
        if b >= 32 and b < 127 and b != 92:  # printable ASCII excluding backslash
            s += chr(Int(b))
        else:
            s += "\\x"
            var hex = "0123456789abcdef"
            s += hex[b >> 4]
            s += hex[b & 0xF]
    s += "'"
    return s

def main():
    with open('text.txt', 'r') as file:
        text = file.read()



    print(text[:20])



#     var tokens = VocabManager.text_to_bytes(text)
    var tokens = string_to_utf8_bytes(text)
#     tokens = text.encode("utf-8") # raw bytes

    print(tokens[:20].__str__())

    tokensInt = map_to_int(tokens) # convert to a list of integers in range 0..255 for convenience

    print(tokensInt[:20].__str__())
#     var ids: List[UInt16] = [4,1,2,1,1,3,1,2,1,4,1,2,4,1,2]
    var ids: List[UInt16] = tokens

#     return
#     print(tokens[:100])
    fn get_stats(ids: List[UInt16]) -> Dict[UInt16Pair, Int]:
        var counts: Dict[UInt16Pair, Int] = Dict[UInt16Pair, Int]()

        var n = ids.__len__()
        if n < 2:
            return counts

        for i in range(n - 1):
            var pair = UInt16Pair(ids[i], ids[i + 1])
            var current = counts.get(pair, 0)
            counts[pair] = current + 1

        return counts



#     print(map_to_int(ids).__str__())


    var stats = get_stats([1,2,1,1,3,1,2,1,4,1,2,4,1,2])

    print("----")

    for item in stats.items():
        print("(", item.key.a, ",", item.key.b, ") =>", item.value)


#     print(map_to_int(ids).__str__())

    def merge(ids: List[UInt16], pair: UInt16Pair, idx: UInt16) -> List[UInt16]:
      var newids: List[UInt16] = List[UInt16]()
      var i: Int = 0
      while i < len(ids):
        if i < len(ids) - 1 and ids[i] == pair.a and ids[i+1] == pair.b:
          newids.append(idx)
          i += 2
        else:
          newids.append(ids[i])
          i += 1
      return newids

    var m = merge(ids, UInt16Pair(1,2), 5)

#     print(map_to_int(m).__str__())


    vocab_size = 276 # the desired final vocabulary size
    num_merges = vocab_size - 256
#     ids = list(tokens) # copy so we don't destroy the original list
#

    stats = get_stats(ids)

    for item in stats.items():
        print("(", item.key.a, ",", item.key.b, ") =>", item.value)

    pair = get_max_pair(stats).value()
    if pair is None:
        return
#     print(pair)


    var merges: Dict[UInt16Pair, Int] = Dict[UInt16Pair, Int]() # (int, int) -> int
    for i in range(num_merges):
        stats = get_stats(ids)
        var pair: Optional[UInt16Pair] = get_max_pair(stats)
        if not pair:
            break
        idx = 256 + i
        print("merging ",pair.value()," into a new token ", idx)
        ids = merge(ids, pair.value(), idx)
        merges[pair.value()] = idx

    var vocab = Dict[Int, List[UInt8]]()
    for idx in range(256):
        vocab[idx] = [idx]

    for merge_item in merges.items(): # (p0, p1), idx
        var cp = vocab[Int(merge_item.key.a)].copy()
        cp.extend(vocab[Int(merge_item.key.b)])
        vocab[merge_item.value] = cp

    for item in vocab.items():
        print("[", item.key ,"]: ", bytes_repr(item.value))

    fn to_byte_list(u8s: List[UInt8]) -> List[Byte]:
        var bytes = List[Byte](capacity=len(u8s))
        for u in u8s:
            bytes.append(Byte(u))  # Convert UInt8 → Byte (SIMD[uint8, 1])
        return bytes

    def decode(ids: List[UInt16]) -> String:
        var text = String()
        for idx in ids:
            var u8_list = vocab[Int(idx)]  # List[UInt8]
            var byte_list = to_byte_list(u8_list)  # List[Byte]
            text.write_bytes(byte_list)  # Now it's Span[Byte]

        return text

    var c = List[UInt16]()
    c = [97, 98, 99, 101, 114, 226, 128, 153, 115, 32, 73, 110, 116]

#     print(decode(c))

    var text_str = String("al the world")
    var tokens_str = string_to_utf8_bytes(text_str)

#     print(tokens_str.__str__())

    var stats_str = get_stats(tokens_str)
    for item in stats_str.items():
        print("(", item.key.a, ",", item.key.b, ") =>", item.value)

    def get_min_pair_by_merges(
        stats: Dict[UInt16Pair, Int],
        merges: Dict[UInt16Pair, Int]
    ) -> Optional[UInt16Pair]:
        for merge in merges.keys():
            for stat in stats.keys():
                if merge == stat:
                    return merge
        return None

    var pair_str = get_min_pair_by_merges(stats_str, merges)

    if pair_str:
        print(pair_str.value())



    def encode(text: String) -> List[UInt16]:
      # given a string, return list of integers (the tokens)
      tokens = string_to_utf8_bytes(text)
      while len(tokens) >= 2:
        stats = get_stats(tokens)
        var pair: Optional[UInt16Pair] = get_min_pair_by_merges(stats, merges)
        if not pair:
          break # nothing else can be merged
        var idx = merges[pair.value()]
        tokens = merge(tokens, pair.value(), idx)
      return tokens

    enc = encode("al the world")
    print(map_to_int(enc).__str__())
    print(decode(enc))

