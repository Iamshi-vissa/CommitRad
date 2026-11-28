# vendor

`libgomp.so.1` is the GNU OpenMP runtime that LightGBM links against. Vercel's Python
runtime does not ship it, so `index.py` preloads this copy when the system has none.

Source: the `libgomp` bundled in the scikit-learn 1.7.2 manylinux2014 x86_64 wheel
(needs glibc 2.17+), with its soname reset to `libgomp.so.1` using `patchelf`.
GCC runtime library, GPL-3.0 with the GCC Runtime Library Exception.
