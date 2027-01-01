PYTHON ?= python3
DRAFT_TARGETS := paper paper-depth paper-cylinders paper-four paper-paths \
                 paper-connectivity paper-torsion paper-universality paper-complete paper-symmetry paper-profiles paper-tails paper-markers

.PHONY: check check-capacity check-four check-four-pairs check-four-compare check-four-second check-four-product check-four-uniform check-four-boundary check-four-scaling check-four-seams check-four-seams-review check-four-lower check-four-nine check-four-extended check-four-extended-compare check-four-square check-planar check-quartic check-census check-first check-second check-second-full check-cores check-pentagon check-hosts check-high-girth check-odd check-lines check-cubic check-grids check-depth check-tubes check-complete paper paper-depth paper-connectivity paper-torsion paper-universality paper-four paper-paths check-paths paper-complete check-boundary check-boundary-review paper-cylinders check-cylinders check-cylinders-long check-cylinders-review
check:
	$(PYTHON) experiments/verification/check_euler.py
	$(PYTHON) experiments/verification/check_sign_runs.py
	$(PYTHON) experiments/verification/check_strip.py
	$(PYTHON) experiments/verification/check_morse.py
	$(PYTHON) experiments/verification/check_support.py
	$(PYTHON) experiments/verification/check_transitions.py --through 12
	$(PYTHON) experiments/verification/check_graded_series.py
	$(PYTHON) experiments/verification/check_continuations.py

check-high-girth:
	$(PYTHON) -B experiments/verification/check_high_girth.py

check-hosts:
	$(PYTHON) experiments/verification/check_hamiltonian.py
	$(PYTHON) experiments/verification/check_strip_hosts.py

tmp/second/ten: experiments/verification/second_ten.cpp
	mkdir -p tmp/second
	$(CXX) -std=c++17 -O3 $< -o $@

tmp/second/nine: experiments/verification/second_nine.cpp
	mkdir -p tmp/second
	$(CXX) -std=c++17 -O3 -Wall -Wextra -pedantic $< -o $@

tmp/second/five: experiments/verification/second_five.cpp
	mkdir -p tmp/second
	$(CXX) -std=c++17 -O3 -Wall -Wextra -pedantic $< -o $@

check-second: check-first tmp/second/nine tmp/second/ten
	$(PYTHON) experiments/verification/check_second_capacity.py
	$(PYTHON) experiments/verification/check_second_small.py tmp/second/nine
	$(PYTHON) experiments/verification/check_second_ten.py tmp/second/ten

check-second-full: check-second tmp/second/five
	$(PYTHON) experiments/verification/check_second_five.py tmp/second/five

check-cores: tmp/second/nine tmp/second/ten
	$(PYTHON) experiments/verification/check_second_cores.py tmp/second/nine tmp/second/ten
	$(PYTHON) experiments/verification/check_odd_rank.py

check-odd: tmp/second/ten
	$(PYTHON) experiments/verification/check_odd.py
	$(PYTHON) experiments/verification/check_second_ten.py tmp/second/ten

check-capacity:
	$(PYTHON) experiments/verification/check_capacity_lex.py
	$(PYTHON) experiments/verification/check_capacity_transition.py

check-lines:
	$(PYTHON) experiments/verification/check_line_graphs.py

check-cylinders:
	$(PYTHON) -B experiments/verification/check_full_boundaries.py
	$(PYTHON) -B experiments/verification/crosscheck_full.py
	$(PYTHON) -B experiments/verification/check_boundary_support.py
	$(PYTHON) -B experiments/verification/check_boundary_ranks.py
	$(PYTHON) -B experiments/verification/check_cylinder.py
	$(PYTHON) -B experiments/verification/check_cylinder_support.py
	$(PYTHON) -B experiments/verification/check_cylinder_top.py

check-cylinders-review:
	$(PYTHON) -B research/reviews/endpoint_arrows.py
	$(PYTHON) -B research/reviews/cylinder_crosscheck.py
	$(PYTHON) -B research/reviews/cone_crosscheck.py
	$(PYTHON) -B research/reviews/cylinder_growth_check.py
	$(PYTHON) -B research/reviews/cylinder_windows.py
	$(PYTHON) -B research/reviews/cylinder_counts.py

check-cylinders-long:
	$(PYTHON) -B experiments/verification/check_cylinder_low.py
	$(PYTHON) -B experiments/verification/check_cylinder_low.py 20

check-four:
	$(PYTHON) experiments/verification/check_four_row_support.py
	$(PYTHON) experiments/verification/check_four_row_cycles.py
	$(PYTHON) experiments/verification/check_four_row_top.py
	$(PYTHON) experiments/verification/check_four_row_bottom.py
	$(PYTHON) experiments/verification/check_four_row_odd.py
	$(PYTHON) experiments/verification/check_four_row_bottom_spheres.py

check-four-pairs:
	mkdir -p tmp/four
	$(PYTHON) experiments/verification/check_four_row_pairs.py > tmp/four/pairs.csv
	cmp tmp/four/pairs.csv experiments/results/four-row-pair-ranks.csv
	$(PYTHON) experiments/verification/check_four_row_top_spheres.py
	$(PYTHON) experiments/verification/check_four_row_bottom_lift.py
	$(PYTHON) experiments/verification/check_four_row_geometric_pairs.py

check-four-compare:
	mkdir -p tmp/four
	$(PYTHON) experiments/verification/check_four_row_pairs.py --pairs > tmp/four/cone.csv
	$(PYTHON) research/reviews/four_pairs.py --pairs > tmp/four/quotient.csv
	cmp tmp/four/cone.csv tmp/four/quotient.csv

check-four-second:
	$(PYTHON) experiments/verification/check_four_row_even_second.py
	$(PYTHON) experiments/verification/check_four_row_odd_second.py
	$(PYTHON) experiments/verification/check_four_row_returns.py
	$(PYTHON) experiments/verification/check_four_row_asymptotic.py

check-four-boundary:
	$(PYTHON) experiments/verification/check_four_row_boundary.py
	$(PYTHON) experiments/verification/check_four_row_closures.py
	$(PYTHON) experiments/verification/check_four_row_trace.py
	$(PYTHON) research/reviews/four_trace.py .

check-four-scaling:
	$(PYTHON) experiments/verification/check_four_row_scaling.py
	$(PYTHON) experiments/verification/check_four_row_seam.py

check-four-seams:
	$(PYTHON) -B experiments/verification/check_four_row_seam_top.py
	$(PYTHON) -B experiments/verification/check_four_row_partial_seams.py
	$(PYTHON) -B experiments/verification/check_four_row_first_loss.py
	$(PYTHON) -B experiments/verification/check_four_row_seam_targets.py
	$(PYTHON) -B experiments/verification/check_four_row_seam_moore.py

check-four-seams-review:
	$(PYTHON) -B research/reviews/seam_signs.py
	$(PYTHON) -B research/reviews/seam_integral.py
	$(PYTHON) -B research/reviews/seam_upper.py
	$(PYTHON) -B research/reviews/seam_targets.py
	$(PYTHON) -B research/reviews/seam_moore.py

check-four-lower:
	$(PYTHON) experiments/verification/check_four_row_support.py
	$(PYTHON) experiments/verification/check_four_row_lower.py
	$(PYTHON) experiments/verification/check_four_row_cyclic_bottom.py
	$(PYTHON) experiments/verification/check_four_row_moore.py

tmp/four/mod27: research/reviews/four_mod27.cpp
	mkdir -p tmp/four
	$(CXX) -std=c++17 -O3 -Wall -Wextra -pedantic $< -o $@

check-four-nine: tmp/four/mod27
	$(PYTHON) experiments/verification/check_four_row_nine.py
	$(PYTHON) research/reviews/four_mod27.py $<

check-four-uniform:
	$(PYTHON) experiments/verification/check_four_row_uniform.py
	$(PYTHON) experiments/verification/check_four_row_denominator.py
	$(PYTHON) research/reviews/four_uniform_extra.py .

check-four-product:
	$(PYTHON) experiments/verification/check_four_row_odd_second_spheres.py
	$(PYTHON) research/reviews/four_product_order.py

tmp/four/batch: experiments/verification/four_row_batch.cpp
	mkdir -p tmp/four
	$(CXX) -std=c++17 -O3 -Wall -Wextra -pedantic $< -o $@

check-four-extended: tmp/four/batch
	$(PYTHON) experiments/verification/check_four_row_extended.py $< > tmp/four/extended.csv
	cmp tmp/four/extended.csv experiments/results/four-row-extended.csv

check-four-extended-compare: tmp/four/batch
	$(PYTHON) experiments/verification/check_four_row_extended.py $< --compare > tmp/four/extended-compare.csv
	cmp tmp/four/extended-compare.csv experiments/results/four-row-extended.csv

check-four-square:
	$(PYTHON) experiments/verification/check_four_row_sq2.py

tmp/plane/scan: experiments/verification/planar_scan.cpp
	mkdir -p tmp/plane
	$(CXX) -std=c++17 -O3 -Wall -Wextra -pedantic $< -o $@

check-planar: tmp/plane/scan
	$(PYTHON) experiments/verification/check_planar.py $<

check-quartic: tmp/plane/scan
	$(PYTHON) experiments/verification/check_quartic21.py $<

tmp/plane/add_ears: experiments/verification/add_ears.cpp
	mkdir -p tmp/plane
	$(CXX) -std=c++17 -O3 -Wall -Wextra -pedantic $< -o $@

CENSUS_SUITE ?= quick
check-census: tmp/plane/scan tmp/plane/add_ears
	@test -n "$(PLANTRI)" || { echo 'Set PLANTRI to the plantri 5.8 executable.'; exit 2; }
	$(PYTHON) experiments/verification/check_census.py "$(PLANTRI)" --suite $(CENSUS_SUITE) --resume

check-first:
	$(PYTHON) experiments/verification/check_first_torsion.py
	$(PYTHON) experiments/verification/check_first_homotopy.py

check-pentagon:
	$(PYTHON) experiments/verification/check_pentagon.py
	$(PYTHON) experiments/verification/check_layered.py
	$(PYTHON) experiments/verification/check_universal_split.py

check-cubic: tmp/plane/scan
	$(PYTHON) experiments/verification/check_cubic.py $<

check-grids:
	$(PYTHON) experiments/verification/check_rectangle_depth.py
	$(PYTHON) experiments/verification/check_periodic_depth.py
	$(PYTHON) experiments/verification/check_grid_area.py
	$(PYTHON) experiments/verification/check_saturation.py
	$(PYTHON) research/reviews/periodic_saturation.py

DEPTH_LAYERS := 01 02 03 04 05 06 07 08 09 10 11 2x2 2x4 2x5 2x2x2 2xC5
check-depth:
	mkdir -p tmp/depth
	$(CXX) -std=c++17 -O3 -Wall -Wextra -pedantic experiments/verification/check_depth.cpp -o tmp/depth/check
	tmp/depth/check $(foreach layer,$(DEPTH_LAYERS),experiments/certificates/depth-$(layer).txt)

TUBE_PROGRAMS := two_layer_cycle closed c5_closed
tmp/depth/%: experiments/verification/check_%.cpp experiments/verification/check_depth.cpp experiments/verification/depth_layers.hpp
	mkdir -p tmp/depth
	$(CXX) -std=c++17 -O3 -Wall -Wextra -pedantic $< -o $@

check-tubes: $(addprefix tmp/depth/,$(TUBE_PROGRAMS))
	tmp/depth/two_layer_cycle
	tmp/depth/closed
	tmp/depth/c5_closed

check-complete:
	$(PYTHON) experiments/verification/check_k14_filling.py
	$(PYTHON) experiments/verification/check_complete_ranks.py
	$(PYTHON) experiments/verification/check_flow_spaces.py

paper:
	./paper/build.sh

paper-depth:
	./paper/build-draft.sh depth

paper-connectivity:
	./paper/build-draft.sh connectivity

paper-torsion:
	./paper/build-draft.sh torsion

paper-universality:
	./paper/build-draft.sh universality

paper-four:
	./paper/build-draft.sh four

check-paths:
	$(PYTHON) paper/paths/check_seven.py
	$(PYTHON) -B paper/paths/check_small_grids.py
	$(PYTHON) -B paper/paths/check_alternating.py

paper-paths:
	./paper/build-draft.sh paths

paper-complete:
	./paper/build-draft.sh complete

check-boundary:
	$(PYTHON) -B experiments/verification/check_complete_residues.py
	$(PYTHON) -B experiments/verification/check_complete_uniform.py
	$(PYTHON) -B experiments/verification/check_complete_seven.py
	$(PYTHON) -B experiments/verification/check_chessboard.py

check-boundary-review:
	$(PYTHON) -B research/reviews/complete_word.py
	$(PYTHON) -B research/reviews/complete_partitions.py

paper-cylinders:
	./paper/build-draft.sh cylinders

.PHONY: papers check-papers
papers: $(DRAFT_TARGETS)

check-papers:
	sh paper/check-builds.sh

REVIEW_PATH = research/reviews/three-row-ade4516
.PHONY: check-three-reviews
check-three-reviews:
	$(PYTHON) -B -c 'import sys; __debug__ or sys.exit("Run with assertions enabled")'
	$(PYTHON) -B $(REVIEW_PATH)/algebra/audit.py
	$(PYTHON) -B $(REVIEW_PATH)/algebra/components.py 150
	$(PYTHON) -B $(REVIEW_PATH)/geometry/audit.py
	$(PYTHON) -B $(REVIEW_PATH)/geometry/filtered_tests.py
	$(PYTHON) -B $(REVIEW_PATH)/refutation/finite_certificate.py
	$(PYTHON) -B $(REVIEW_PATH)/refutation/second_order.py
	$(PYTHON) -B $(REVIEW_PATH)/refutation/arithmetic.py

tmp/three/prior: experiments/verification/check_three_prior.cpp
	mkdir -p tmp/three
	$(CXX) -std=c++17 -O2 -Wall -Wextra -pedantic $< -o $@

.PHONY: check-three-prior
check-three-prior: tmp/three/prior
	$(PYTHON) -B experiments/verification/check_three_prior.py $<

.PHONY: check-threshold check-threshold-lean
check-threshold:
	$(PYTHON) -B experiments/verification/check_threshold.py

check-threshold-lean:
	$(PYTHON) -B experiments/verification/check_threshold.py --lean

.PHONY: check-threshold-review
check-threshold-review:
	@set -eu; d=$$(mktemp -d); trap 'rm -rf "$$d"' EXIT; \
	$(PYTHON) -B experiments/verification/check_threshold.py --emit "$$d/Checked.lean"; \
	$(PYTHON) -B research/reviews/witness-dcec81f/audit.py \
	    research/proofs/ten-column-witness.md \
	    formalization/lean/StripWitness.lean "$$d/Checked.lean"

REVISED_PATH = research/reviews/three-row-736c636
.PHONY: check-three-revision
check-three-revision:
	$(PYTHON) -B -c 'import sys; __debug__ or sys.exit("Run with assertions enabled")'
	$(PYTHON) -B $(REVISED_PATH)/geometry/arithmetic.py
	$(PYTHON) -B $(REVISED_PATH)/geometry/markers.py
	$(PYTHON) -B $(REVISED_PATH)/geometry/deletion.py
	$(PYTHON) -B $(REVISED_PATH)/algebra/check_lifts.py --through 100
	$(PYTHON) -B $(REVISED_PATH)/algebra/check_counts.py --direct 22 --paths 150

.PHONY: check-three-paper-review
check-three-paper-review:
	$(PYTHON) -B research/reviews/three-row-d8f3c69/verify.py

UNIFORM_PATH = experiments/verification/three_uniform
UNIFORM_REVIEW = research/reviews/three-uniform
.PHONY: check-three-uniform check-three-uniform-review
check-three-uniform:
	$(PYTHON) -B $(UNIFORM_PATH)/check.py
	$(PYTHON) -B $(UNIFORM_PATH)/examples.py

check-three-uniform-review:
	$(PYTHON) -B $(UNIFORM_REVIEW)/verify_words.py $(UNIFORM_PATH)
	$(PYTHON) -B $(UNIFORM_REVIEW)/verify_models.py $(UNIFORM_PATH)
	$(PYTHON) -B $(UNIFORM_REVIEW)/verify_witnesses.py $(UNIFORM_PATH)
	$(PYTHON) -B $(UNIFORM_REVIEW)/verify_retractions.py $(UNIFORM_PATH)
	$(PYTHON) -B $(UNIFORM_REVIEW)/verify_negative.py $(UNIFORM_PATH)

CUTOFF_PATH = experiments/verification/three_cutoff
.PHONY: check-three-cutoff check-three-cutoff-lean check-three-cutoff-regenerate
check-three-cutoff:
	$(PYTHON) -B $(CUTOFF_PATH)/check.py

check-three-cutoff-lean:
	lean -DwarningAsError=true formalization/lean/MarkedGap.lean

check-three-cutoff-regenerate:
	@set -eu; d=$$(mktemp -d); trap 'rm -rf "$$d"' EXIT; \
	$(PYTHON) -B $(CUTOFF_PATH)/generate.py > "$$d/maps.txt"; \
	cmp $(CUTOFF_PATH)/maps.txt "$$d/maps.txt"

.PHONY: check-three-cutoff-review
check-three-cutoff-review:
	$(PYTHON) -B research/reviews/three-cutoff/audit.py $(CUTOFF_PATH)/maps.txt --flips

.PHONY: check-three-ranks-lean
check-three-ranks-lean:
	@set -eu; d=$$(mktemp -d); trap 'rm -rf "$$d"' EXIT; \
	cd formalization/lean; export LEAN_PATH="$$d"; \
	lean -DwarningAsError=true -o "$$d/GridEuler.olean" GridEuler.lean; \
	lean -DwarningAsError=true -o "$$d/ThreeRanks.olean" ThreeRanks.lean; \
	lean -DwarningAsError=true ThreeEulerCheck.lean

.PHONY: check-three-ranks-review
check-three-ranks-review:
	$(PYTHON) -B research/reviews/three-ranks/check_series.py

.PHONY: check-three-tables-data check-three-tables-lean check-three-tables-review
check-three-tables-data:
	@set -eu; d=$$(mktemp -d); trap 'rm -rf "$$d"' EXIT; \
	$(PYTHON) -B $(CUTOFF_PATH)/lean_data.py > "$$d/ThreeColumnData.lean"; \
	cmp formalization/lean/ThreeColumnData.lean "$$d/ThreeColumnData.lean"

check-three-tables-lean:
	$(PYTHON) -B $(CUTOFF_PATH)/replay_lean.py

check-three-tables-review:
	@set -eu; d=$$(mktemp -d); trap 'rm -rf "$$d"' EXIT; \
	cp formalization/lean/ThreeColumnData.lean $(CUTOFF_PATH)/maps.txt "$$d"; \
	$(PYTHON) -B research/reviews/three-tables/check_columns.py "$$d"

.PHONY: check-three-cones-review
check-three-cones-review:
	$(PYTHON) -B research/reviews/three-cones/semantic_check.py

.PHONY: check-three-terminal-review
check-three-terminal-review:
	$(PYTHON) -B research/reviews/three-terminal/check_terminal_bases.py

.PHONY: check-three-finite-review
check-three-finite-review:
	$(PYTHON) -B research/reviews/three-finite/verify.py 180
	$(PYTHON) -B research/reviews/three-finite/alternate.py 180

.PHONY: check-three-attachments-review
check-three-attachments-review:
	$(PYTHON) -B research/reviews/three-attachments/arrow/check_rows.py --through 24 --direct 7
	$(PYTHON) -B research/reviews/three-attachments/maps/check_images.py --through 12
	$(PYTHON) -B research/reviews/three-attachments/graph_images.py --through 13 --vertices 4

.PHONY: check-three-four-start check-three-raw-inclusions
check-three-four-start:
	$(PYTHON) -B research/reviews/three-direct/topology/four_columns.py

check-three-raw-inclusions:
	$(PYTHON) -B research/reviews/three-direct/relative/check_raw.py \
	    4,3,0 4,3,2 4,3,3 5,3,0 5,3,2 5,3,3 \
	    6,3,0 6,3,2 6,3,3 7,2,0 7,2,2 7,2,3

.PHONY: check-three-exterior check-three-exterior-review
check-three-exterior:
	$(PYTHON) -B research/reviews/three-attachments/maps/check_targets.py --through 12 --series 55 --direct-lengths 5
	$(PYTHON) -B research/reviews/three-attachments/maps/check_padding.py --through 100

EXTERIOR_REVIEW = research/reviews/three-exterior
check-three-exterior-review:
	$(PYTHON) -B -I $(EXTERIOR_REVIEW)/field/check_field.py
	$(PYTHON) -B $(EXTERIOR_REVIEW)/integral/check_integral.py 24
	$(PYTHON) -B $(EXTERIOR_REVIEW)/targets/check.py
	$(PYTHON) -B $(EXTERIOR_REVIEW)/targets/board.py 9
	$(PYTHON) -B $(EXTERIOR_REVIEW)/targets/pi.py

.PHONY: check-three-long-review
check-three-long-review:
	$(PYTHON) -B research/reviews/three-row-a2346a1/core/grid.py
	$(PYTHON) -B research/reviews/three-row-a2346a1/core/ten.py
	$(PYTHON) -B research/reviews/three-row-a2346a1/core/arithmetic.py
	$(PYTHON) -B research/reviews/three-row-a2346a1/topology/check.py
	$(PYTHON) -B research/reviews/three-row-a2346a1/integral/check.py

.PHONY: check-three-windows-review
check-three-windows-review:
	$(PYTHON) -B research/reviews/three-windows/review.py formalization/lean/ThreeColumnData.lean

.PHONY: check-three-effective-review
check-three-effective-review:
	$(PYTHON) -B research/reviews/three-effective/coefficients/check.py
	$(PYTHON) -B research/reviews/three-effective/coefficients/support.py
	$(PYTHON) -B research/reviews/three-effective/short/check_small.py

.PHONY: check-three-bridge-review
check-three-bridge-review:
	$(PYTHON) -B $(CUTOFF_PATH)/replay_lean.py --bridge-only

.PHONY: check-three-grid-review check-three-grid-lean
check-three-grid-review:
	lean -j1 -DElab.async=false -DwarningAsError=true research/reviews/three-grid/Small.lean
	lean -j1 -DElab.async=false -DwarningAsError=true research/reviews/three-grid/Morse.lean

check-three-grid-lean:
	$(PYTHON) -B $(CUTOFF_PATH)/replay_lean.py --review --recheck

THREE_CUTOFF_REVIEW = research/reviews/three-row-cutoff
.PHONY: check-three-interpolation-review
check-three-interpolation-review:
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/core/graph_checks.py
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/core/cw_search.py
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/core/integral_diagrams.py
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/core/quotient_check.py
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/core/k7_check.py
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/kernels/check_extensions.py
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/kernels/check_pullback.py
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/images/verify_diagrams.py
	PYTHON="$(PYTHON)" sh $(THREE_CUTOFF_REVIEW)/uniform/run.sh
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/second/stress_uniform.py
	$(PYTHON) -B $(THREE_CUTOFF_REVIEW)/second/state_bounds.py

THREE_SYM = research/reviews/three-symmetry
.PHONY: paper-symmetry check-three-symmetry-review check-three-symmetry-long
paper-symmetry:
	./paper/build-draft.sh symmetry

check-three-symmetry-review:
	$(PYTHON) -B $(THREE_SYM)/graded/seam_check.py 100
	$(PYTHON) -B $(THREE_SYM)/graded/morse_grid.py 1 2 3 4 5 6 7 8 9
	$(PYTHON) -B $(THREE_SYM)/graded/raw_halves.py 1 2 3 4 5 6 7 8 9 10
	$(PYTHON) -B $(THREE_SYM)/graded/generic_columns.py 10 13 21 24
	$(PYTHON) -B $(THREE_SYM)/graded/row_columns.py 11
	$(PYTHON) -B $(THREE_SYM)/prior/check.py
	$(PYTHON) -B $(THREE_SYM)/fixed/check.py --max-m 5 --relative-m 8 --euler-m 40

check-three-symmetry-long: check-three-symmetry-review
	$(PYTHON) -B $(THREE_SYM)/graded/morse_grid.py 10 11
	$(PYTHON) -B $(THREE_SYM)/graded/raw_halves.py 11 12 13 14 15
	$(PYTHON) -B $(THREE_SYM)/graded/generic_columns.py 11 20 25 30 31 44
	$(PYTHON) -B $(THREE_SYM)/graded/row_columns.py 16
	$(PYTHON) -B $(THREE_SYM)/graded/row_columns.py --triangular 20
	$(PYTHON) -B $(THREE_SYM)/fixed/check.py --max-m 7 --relative-m 11 --euler-m 80
	cd $(THREE_SYM)/fixed && $(PYTHON) -B -c 'from check import homology, orbit_masks, predictions; a,c=homology(orbit_masks(24,"C"),relative=True); assert __debug__ and a==predictions(12)["C",0,12]=={12:1057,13:2}; print(c,a)'

.PHONY: check-three-actions
check-three-actions:
	$(PYTHON) -B $(THREE_SYM)/actions/verify.py 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44
	$(PYTHON) -B $(THREE_SYM)/actions/quotient.py 6

.PHONY: check-three-symmetry
check-three-symmetry:
	$(PYTHON) -B paper/symmetry/test_formulas.py 160
	$(PYTHON) -B $(THREE_SYM)/blind/character.py
	$(PYTHON) -B $(THREE_SYM)/blind/seams.py --max 12 --diagonal
	$(PYTHON) -B $(THREE_SYM)/blind/compare.py

.PHONY: check-three-orbits
check-three-orbits:
	$(PYTHON) -B $(THREE_SYM)/blind/seams.py --max 12
	$(PYTHON) -B $(THREE_SYM)/blind/seams.py --lift 24
	$(PYTHON) -B $(THREE_SYM)/blind/seams.py --lift 25
	$(PYTHON) -B $(THREE_SYM)/blind/crosscheck.py --rawOrbit 7
	$(PYTHON) -B $(THREE_SYM)/blind/crosscheck.py --first 11 --last 20 --fixedOnly --rawFixed 14
	$(PYTHON) -B $(THREE_SYM)/actions/quotient_morse.py 2 3 4 5 6 7 8 9 10 11

THREE_INTERACTION = research/reviews/three-row-interaction
.PHONY: check-three-interaction
check-three-interaction:
	$(PYTHON) -B $(THREE_INTERACTION)/limits/check_presentations.py
	$(PYTHON) -B $(THREE_INTERACTION)/limits/check_states.py
	$(PYTHON) -B $(THREE_INTERACTION)/refined/check_base.py
	$(PYTHON) -B $(THREE_INTERACTION)/refined/check_refinement.py
	$(PYTHON) -B $(THREE_INTERACTION)/refined/check_mixed.py
	$(PYTHON) -B $(THREE_INTERACTION)/refined/check_reindex.py
	$(PYTHON) -B $(THREE_INTERACTION)/cuts/check_cut.py
	$(PYTHON) -B $(THREE_INTERACTION)/cuts/check_lengths.py
	$(PYTHON) -B $(THREE_INTERACTION)/relations/verify.py

.PHONY: paper-markers
paper-markers:
	./paper/build-draft.sh markers

THREE_MARKERS = research/reviews/three-markers
.PHONY: check-markers check-markers-review check-markers-all
check-markers:
	$(PYTHON) -B $(THREE_MARKERS)/original/marker_certificate.py
	$(PYTHON) -B $(THREE_MARKERS)/original/maximal_count.py
	$(PYTHON) -B $(THREE_MARKERS)/original/rank42.py
	$(PYTHON) -B $(THREE_MARKERS)/original/geometry140.py
	$(PYTHON) -B $(THREE_MARKERS)/original/extension.py
	$(PYTHON) -B $(THREE_MARKERS)/boundary.py
	$(PYTHON) -B $(THREE_MARKERS)/review/check_order.py

check-markers-review:
	$(PYTHON) -B $(THREE_MARKERS)/review/check_words.py
	$(PYTHON) -B $(THREE_MARKERS)/review/check_transfer.py
	$(PYTHON) -B $(THREE_MARKERS)/review/check_covers.py
	$(PYTHON) -B $(THREE_MARKERS)/review/check_diagonal.py

check-markers-all: check-markers check-markers-review
	$(PYTHON) -B $(THREE_MARKERS)/original/rank140.py
	$(PYTHON) -B $(THREE_MARKERS)/review/check_morse.py

.PHONY: check-markers-fourteen
check-markers-fourteen:
	$(PYTHON) -B $(THREE_MARKERS)/original/extension374.py

.PHONY: check-markers-levels
check-markers-levels:
	$(PYTHON) -B $(THREE_MARKERS)/original/levels374.py

THREE_TAILS = research/reviews/three-tails
.PHONY: check-three-tails check-three-tails-long
check-three-tails:
	$(PYTHON) -B $(THREE_TAILS)/minimum/verify.py
	$(PYTHON) -B $(THREE_TAILS)/square/verify.py 6
	$(PYTHON) -B $(THREE_TAILS)/spatial/gate_check.py

check-three-tails-long:
	$(PYTHON) -B $(THREE_TAILS)/second/grid_check.py 10
	$(PYTHON) -B $(THREE_TAILS)/second/torsion_map.py 11
	$(PYTHON) -B $(THREE_TAILS)/spatial/direct_check.py

.PHONY: check-three-tails-selected
check-three-tails-selected:
	$(PYTHON) -B $(THREE_TAILS)/selected/direct_grid.py
	$(PYTHON) -B $(THREE_TAILS)/selected/selected_boards.py
	$(PYTHON) -B $(THREE_TAILS)/selected/arrows.py
	$(PYTHON) -B $(THREE_TAILS)/calculator/check.py

.PHONY: check-three-tails-extended
check-three-tails-extended:
	$(PYTHON) -B $(THREE_TAILS)/selected/direct_grid.py 12 9
	$(PYTHON) -B $(THREE_TAILS)/second/grid_check.py 12
	$(PYTHON) -B $(THREE_TAILS)/second/torsion_map.py 12

.PHONY: paper-tails
paper-tails:
	./paper/build-draft.sh tails

.PHONY: check-length-profiles check-length-profile-review
check-length-profiles:
	$(PYTHON) -B $(THREE_INTERACTION)/profiles/verify_isolated.py
	$(PYTHON) -B $(THREE_INTERACTION)/profiles/verify_intervals.py
	$(PYTHON) -B $(THREE_INTERACTION)/profiles/verify_arbitrary.py

check-length-profile-review:
	$(PYTHON) -B $(THREE_INTERACTION)/sharp/check.py
	$(PYTHON) -B $(THREE_INTERACTION)/sharp/valley.py

.PHONY: check-three-54
check-three-54:
	$(PYTHON) -B research/reviews/three-row-3b40443/run_checks.py

.PHONY: check-length-adjacent
check-length-adjacent:
	$(PYTHON) -B $(THREE_INTERACTION)/adjacent/audit.py

.PHONY: check-three-periodic
check-three-periodic:
	$(PYTHON) -B $(THREE_INTERACTION)/cuts/check_further.py
	$(PYTHON) -B $(THREE_INTERACTION)/cuts/check_periodic.py
	$(PYTHON) -B $(THREE_INTERACTION)/periods/check.py
	$(PYTHON) -B $(THREE_INTERACTION)/periods/cone.py
	$(PYTHON) -B $(THREE_INTERACTION)/last-cut/check.py

.PHONY: paper-profiles
paper-profiles:
	./paper/build-draft.sh profiles

.PHONY: check-profile-manuscript
check-profile-manuscript:
	$(PYTHON) -B $(THREE_INTERACTION)/manuscript/verify_profiles.py
