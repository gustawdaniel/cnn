from gpu import thread_idx, block_idx, warp, barrier
from gpu.host import DeviceContext, DeviceBuffer, HostBuffer
from gpu.memory import AddressSpace
from memory import stack_allocation
from layout import Layout, LayoutTensor
from math import iota
from sys import sizeof

alias dtype = DType.uint32
alias blocks = 4
alias threads = 4
alias elements_in = blocks * threads
alias layout = Layout.row_major(blocks, threads)
alias InTensor = LayoutTensor[dtype, layout, MutableAnyOrigin]

def main():
    var ctx = DeviceContext()

    var in_buffer = ctx.enqueue_create_buffer[dtype](elements_in)

    with in_buffer.map_to_host() as host_buffer:
        iota(host_buffer.unsafe_ptr(), elements_in)
        print(host_buffer)

    var in_tensor = LayoutTensor[dtype, layout](in_buffer)

    fn print_values_kernel(in_tensor: InTensor):
        var bid = block_idx.x
        var tid = thread_idx.x
        print("block:", bid, "thread:", tid, "val:", in_tensor[bid, tid])

    ctx.enqueue_function[print_values_kernel](
        in_tensor, grid_dim=blocks, block_dim=threads,
    )
    ctx.synchronize()
