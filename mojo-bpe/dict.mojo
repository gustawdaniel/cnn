from libs.compact_dict.generic_dict import Dict, Keyable, KeysBuilder
# from libs.compact_dict.generic_dict import Dict, Keyable, KeysBuilder
from testing import assert_equal

@fieldwise_init
struct Person(Keyable, Copyable, Movable):
    var name: String
    var age: Int

    fn accept[T: KeysBuilder](self, keys_builder: T):
        keys_builder.add_buffer[DType.uint8](self.name.unsafe_ptr(), len(self.name))
        keys_builder.add[DType.uint64, 20](self.age)

fn main() raises:
    pass
    var p1 = Person("Maxim", 42)
#     var p2 = Person("Maximilian", 62)
#     var p3 = Person("Alex", 25)
#     var p4 = Person("Maria", 28)
#     var p5 = Person("Daria", 13)
#     var p6 = Person("Max", 31)
#
    var d = Dict[Int]()
    _ = d.put(p1, 1)
#     _ = d.put(p2, 11)
#     _ = d.put(p3, 111)
#     _ = d.put(p4, 1111)
#     _ = d.put(p5, 11111)
#     _ = d.put(p6, 111111)
#
#     assert_equal(d.get(p1, 0), 1)
#     assert_equal(d.get(p2, 0), 11)
#     assert_equal(d.get(p3, 0), 111)
#     assert_equal(d.get(p4, 0), 1111)
#     assert_equal(d.get(p5, 0), 11111)
#     assert_equal(d.get(p6, 0), 111111)
