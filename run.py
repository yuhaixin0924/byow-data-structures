#!/usr/bin/env python3
"""Build and launch the C++ native game."""
import argparse
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-only",action="store_true")
    p.add_argument("--build-dir",type=Path,default=ROOT/"build-native")
    a=p.parse_args()
    d=a.build_dir.resolve()
    subprocess.run(["cmake","-S",str(ROOT),"-B",str(d),"-DCMAKE_BUILD_TYPE=Release"],check=True)
    subprocess.run(["cmake","--build",str(d),"--config","Release"],check=True)
    if not a.build_only:
        exe=next((x for x in (d/"byow_native.exe",d/"Release/byow_native.exe",d/"byow_native") if x.is_file()),None)
        if exe is None: raise FileNotFoundError("Native executable missing")
        return subprocess.call([str(exe)],cwd=ROOT)
    return 0
if __name__=="__main__": raise SystemExit(main())
