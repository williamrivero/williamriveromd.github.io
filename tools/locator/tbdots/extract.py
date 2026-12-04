#!/usr/bin/env python3
"""Official-only workbook extraction; shared importer also reconciles facility links.
Usage: python tools/locator/tbdots/extract.py /tmp/PhilHealth_Centers_Nationwide.xlsx
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from import_philhealth import main
if __name__ == '__main__': main()
