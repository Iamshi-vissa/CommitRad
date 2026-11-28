"""Vercel entrypoint: exposes the FastAPI ``app`` from the ``src/`` package layout."""

import ctypes
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Vercel's Python runtime has no git binary. GitPython (via PyDriller) refuses to import
# without one unless told to stay quiet; pre-computed results still work, and live analysis
# returns a 503 explaining that git is missing.
os.environ.setdefault("GIT_PYTHON_REFRESH", "quiet")

# LightGBM links against libgomp (OpenMP), which the runtime lacks. Preload the vendored
# copy globally so LightGBM's own load of "libgomp.so.1" resolves to it.
try:
    ctypes.CDLL("libgomp.so.1", mode=ctypes.RTLD_GLOBAL)
except OSError:
    ctypes.CDLL(str(ROOT / "vendor" / "libgomp.so.1"), mode=ctypes.RTLD_GLOBAL)

sys.path.insert(0, str(ROOT / "src"))

from commitrad.api import app  # noqa: E402

__all__ = ["app"]
