from time import perf_counter_ns
# from string_dict import Dict as StringDict
from libs.compact_dict.generic_dict.dict import Dict as StringDict


alias NUM = 1_000_000

def main():
    var keys = List[String](capacity = NUM)
    for i in range(NUM):
        keys[i] = "k"+String(i)

    var start = perf_counter_ns()

    var dic =  StringDict[Int]()