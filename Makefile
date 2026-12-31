PYTHON ?= python3

.PHONY: check check-four check-grids check-depth check-complete paper paper-depth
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
	$(PYTHON) experiments/verification/check_four_row_bottom.py
	$(PYTHON) experiments/verification/check_four_row_odd.py
	$(PYTHON) experiments/verification/check_four_row_bottom_spheres.py

check-grids:
	$(PYTHON) experiments/verification/check_rectangle_depth.py
	$(PYTHON) experiments/verification/check_periodic_depth.py
	$(PYTHON) experiments/verification/check_grid_area.py

DEPTH_LAYERS := 01 02 03 04 05 06 07 08 09 10 11 2x2 2x4 2x5 2x2x2
check-depth:
	mkdir -p tmp/depth
	$(CXX) -std=c++17 -O3 -Wall -Wextra -pedantic experiments/verification/check_depth.cpp -o tmp/depth/check
	tmp/depth/check $(foreach layer,$(DEPTH_LAYERS),experiments/certificates/depth-$(layer).txt)

check-complete:
	$(PYTHON) experiments/verification/check_k14_filling.py
	$(PYTHON) experiments/verification/check_complete_ranks.py
	$(PYTHON) experiments/verification/check_flow_spaces.py

paper:
	./paper/build.sh

paper-depth:
	./paper/build-draft.sh depth
