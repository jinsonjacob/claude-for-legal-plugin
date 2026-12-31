#!/usr/bin/env python3
"""Render the extraneous-clause report."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from render_comprehensive_report import main


if __name__ == "__main__":
    main(category="extraneous-clause")
