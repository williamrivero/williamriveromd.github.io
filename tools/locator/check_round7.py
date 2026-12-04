#!/usr/bin/env python3
"""NHFR data-only entry point. Use the prepared scratch venv (Shapely/pyshp)."""
import argparse,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--build',action='store_true');ap.add_argument('--population',type=Path,default=Path.home()/'Downloads/Dialysis Locator/population');a=ap.parse_args()
 def run(*args):subprocess.run([sys.executable,*map(str,args)],cwd=ROOT,check=True)
 mode=() if a.build else ('--check',)
 run('tools/locator/nhfr/build.py',*mode)
 run('tools/locator/build_locator_data.py',*mode)
 for kind in ('yakap','gamot','tbdots'):run('tools/locator/'+kind+'/build.py',*mode)
 run('tools/locator/build_counts.py',*mode)
 if a.build:run('tools/locator/report_activation_sizes.py')
 run('tools/locator/test_round7_data.py');run('tools/locator/test_no_google_data.py')
 run('tools/locator/test_rendered_coordinates.py','--population',a.population)
if __name__=='__main__':main()
