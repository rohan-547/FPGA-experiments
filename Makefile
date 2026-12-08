.PHONY: test clean

test:
	rm -f tb/results.xml
	$(MAKE) -C tb
	python3 scripts/check_results.py

clean:
	$(MAKE) -C tb clean
	rm -rf tb/sim_build tb/results.xml