MODULES = hello_adder

.PHONY: test clean

test:
	rm -f tb/results_*.xml
	for m in $(MODULES); do \
	  $(MAKE) -C tb TOPLEVEL=$$m MODULE=test_$$m \
	    SIM_BUILD=sim_build_$$m COCOTB_RESULTS_FILE=results_$$m.xml || exit 1; \
	done
	python3 scripts/check_results.py

clean:
	rm -rf tb/sim_build* tb/results*.xml