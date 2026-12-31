PYTHON ?= python3

.PHONY: check check-four check-grids check-complete paper
check:
	$(PYTHON) experiments/verification/check_euler.py
	$(PYTHON) experiments/verification/check_strip.py
	$(PYTHON) experiments/verification/check_morse.py
	$(PYTHON) experiments/verification/check_support.py
	$(PYTHON) experiments/verification/check_transitions.py --through 12
	$(PYTHON) experiments/verification/check_graded_series.py
	$(PYTHON) experiments/verification/check_continuations.py

check-four:
	$(PYTHON) experiments/verification/check_four_row_support.py
	$(PYTHON) experiments/verification/check_four_row_cycles.py
	$(PYTHON) experiments/verification/check_four_row_top.py

check-grids:
	$(PYTHON) experiments/verification/check_rectangle_depth.py
	$(PYTHON) experiments/verification/check_periodic_depth.py
	$(PYTHON) experiments/verification/check_grid_area.py

check-complete:
	$(PYTHON) experiments/verification/check_k14_filling.py
	$(PYTHON) experiments/verification/check_complete_ranks.py
	$(PYTHON) experiments/verification/check_flow_spaces.py

paper:
	./paper/build.sh
