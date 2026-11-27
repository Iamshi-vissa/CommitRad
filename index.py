"""Vercel entrypoint: exposes the FastAPI ``app`` from the ``src/`` package layout."""

import os
import sys
from pathlib import Path

# Vercel's Python runtime has no git binary. GitPython (via PyDriller) refuses to import
# without one unless told to stay quiet; pre-computed results still work, and live analysis
# returns a 503 explaining that git is missing.
os.environ.setdefault("GIT_PYTHON_REFRESH", "quiet")
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from commitrad.api import app

__all__ = ["app"]
