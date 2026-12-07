# Tracking a vortex along a soft phase variation

Run `python zero_shift.py` using Python and mpmath. The script locates zeros of the theta expansion for the indicated cell sizes and phase slices, compares truncation and working precision, and tests the zero displacement against its first-order prediction. The [saved results](results.json) contain the primary roots, repeated calculations and the opposite-slice test. The minimum distance to a translate is probed by the relative displacement of two slices. This is a numerical cross-check of the phase construction.
