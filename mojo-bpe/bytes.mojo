def main():
    var hex = "0123456789abcdef"
    var b = 255
    print(hex[b >> 4])
    print(hex[b & 0xF])

    var l = List[UInt8](3)

    var g = l.copy()
    g.extend([5])

    print(g.__str__())

    var s = String()
    var c = List[UInt8]()
    c = [97, 98, 99]

    print(c.__str__())

    s.write_bytes(c)

    print(s)
#     print(chr(97), chr(98), chr(99))