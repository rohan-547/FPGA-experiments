SIM ?= icarus
TOPLEVEL_LANG ?= verilog
VERILOG_SOURCES = $(sort $(wildcard $(CURDIR)/../rtl/*.sv))
COMPILE_ARGS += -g2012

TOPLEVEL ?= hello_adder
MODULE ?= test_hello_adder

include $(shell cocotb-config --makefiles)/Makefile.sim