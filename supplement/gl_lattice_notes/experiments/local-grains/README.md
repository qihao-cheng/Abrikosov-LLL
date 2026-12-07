# Overlap rows and local phase displacements

Run `python phase_windows.py` with NumPy to reproduce [the phase-window comparisons](results.json). The test compares the deficit of a phase-modulated comb to its discrete curvature for smooth, random and explicitly structured phases. Run `python check_overlap_rows.py` to reproduce [the row tests](overlap-rows.json) with the Python standard library. They compare row projections and finite Weyl overlaps at $m=3,4,6$. The original row run used seed 20261118. The public driver executes the same scalar sums on the current machine.

The tests sample specific pure states. The hypothesis connecting a measured row overlap to a small deficit must be supplied separately for the local matching argument.
