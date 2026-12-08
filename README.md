# fpga-exps

FPGA matrix-multiplication accelerator, written in RTL (SystemVerilog),
verified with cocotb.

![ci](https://github.com/rohan-547/FPGA-Experiments/actions/workflows/ci.yml/badge.svg)

## Status
Phase 0: tooling and CI.

## Toolchain
- Simulation: Icarus Verilog, cocotb (Ubuntu)
- Synthesis: Vivado <version> (Windows)

## Run the tests
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    make test

## Results
(see RESULTS.md)