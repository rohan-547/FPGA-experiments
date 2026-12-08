import random
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, ReadOnly


@cocotb.test()
async def adder_random(dut):
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())

    dut.rst.value = 1
    dut.a.value = 0
    dut.b.value = 0
    for _ in range(2):
        await RisingEdge(dut.clk)
    await FallingEdge(dut.clk)
    dut.rst.value = 0

    for _ in range(200):
        a = random.randrange(256)
        b = random.randrange(256)
        dut.a.value = a
        dut.b.value = b
        await RisingEdge(dut.clk)      # the register captures a+b here
        await ReadOnly()               # let the update settle before reading
        assert int(dut.sum.value) == a + b, f"{a}+{b} gave {int(dut.sum.value)}"
        await FallingEdge(dut.clk)     # leave ReadOnly so we may write again