#!/usr/bin/env python3
"""Offline data-only build/check entry point; never generates HTML or UI assets."""
import argparse,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--build',action='store_true');ap.add_argument('--population',type=Path,default=Path.home()/'Downloads/Dialysis Locator/population');args=ap.parse_args()
 def run(*parts):subprocess.run([sys.executable,*map(str,parts)],cwd=ROOT,check=True)
 for kind in ('yakap','gamot','tbdots'):run('tools/locator/'+kind+'/build.py',*(() if args.build else ('--check',)))
 run('tools/locator/build_counts.py',*(() if args.build else ('--check',)))
 if args.build:run('tools/locator/report_activation_sizes.py')
 run('tools/locator/test_no_google_data.py');run('tools/locator/test_round6_data.py')
 run('tools/locator/test_round4_data.py');run('tools/locator/test_address_overrides.py')
 run('tools/locator/test_rendered_coordinates.py','--population',args.population)
if __name__=='__main__':main()
