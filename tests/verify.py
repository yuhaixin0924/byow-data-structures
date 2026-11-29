#!/usr/bin/env python3
"""Build and run C++ algorithm and session tests."""
import argparse
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-dir",type=Path,default=ROOT/"build/core-verify")
    p.add_argument("--skip-build",action="store_true")
    a=p.parse_args()
    d=str(a.build_dir.resolve())
    if not a.skip_build:
        subprocess.run(["cmake","-S",str(ROOT),"-B",d,"-DBYOW_BUILD_NATIVE=OFF"],check=True)
        subprocess.run(["cmake","--build",d,"--config","Release","--target","core_tests","session_tests"],check=True)
    subprocess.run(["ctest","--test-dir",d,"-C","Release","--output-on-failure"],check=True)
if __name__=="__main__": main()
