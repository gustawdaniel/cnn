def main():
    var str_utf8 = "ćllo"
    print(str_utf8)
#     var bytes = List[Byte](capacity=len(str_uft8))
#     for u in str_utf8:
#         bytes.append(Byte(u))
#     print(bytes)
    var bytes = str_utf8.as_bytes()
    for b in bytes:
        print(b)