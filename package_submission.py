#!/usr/bin/env python3
"""Package only Windows runtime, assets, licenses and C++ sources. Limit: 100 MB."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile
ROOT=Path(__file__).resolve().parent
LIMIT=100_000_000
DLLS=("sfml-graphics-3.dll","sfml-window-3.dll","sfml-system-3.dll","libgcc_s_seh-1.dll","libstdc++-6.dll","libwinpthread-1.dll")
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime",type=Path,default=ROOT/"platforms/Windows/Native")
    parser.add_argument("--output",type=Path,default=ROOT/"dist/花神遗迹_Windows_程序与源码.zip")
    a=parser.parse_args()
    files={}
    def add(path,name): files[name]=path.read_bytes()
    add(a.runtime/"byow_native.exe","程序/byow_native.exe")
    for name in DLLS: add(a.runtime/name,"程序/"+name)
    for folder in ("assets","licenses"):
        for path in sorted((ROOT/folder).rglob("*")):
            if path.is_file(): add(path,"程序/"+path.relative_to(ROOT).as_posix())
    add(a.runtime/"licenses/SFML.md","程序/licenses/SFML.md")
    audio=ROOT/".tools/SFML/extlibs/headers/miniaudio/miniaudio.h"
    if not audio.is_file():
        audio=ROOT/"build-native/_deps/sfml-src/extlibs/headers/miniaudio/miniaudio.h"
    if audio.is_file():
        data=audio.read_text(encoding="utf8")
        index=data.rfind("ALTERNATIVE 1")
        if index<0: raise RuntimeError("miniaudio license not found")
        files["程序/licenses/miniaudio.txt"]=data[index:].encode("utf8")
    else:
        add(a.runtime/"licenses/miniaudio.txt","程序/licenses/miniaudio.txt")
    for folder in ("src","tests"):
        for path in sorted((ROOT/folder).rglob("*")):
            if path.is_file() and path.suffix in (".cpp",".hpp",".py",".txt"):
                add(path,"源码核查/"+path.relative_to(ROOT).as_posix())
    for name in ("README.md","CMakeLists.txt","THIRD_PARTY.md","游戏交接说明.md","run.py","package_submission.py"):
        add(ROOT/name,"源码核查/"+name)
    files["启动游戏.vbs"]=('Option Explicit\r\nDim shell, files, folder\r\n'
        'Set shell = CreateObject("WScript.Shell")\r\n'
        'Set files = CreateObject("Scripting.FileSystemObject")\r\n'
        'folder = files.BuildPath(files.GetParentFolderName(WScript.ScriptFullName), "程序")\r\n'
        'shell.CurrentDirectory = folder\r\n'
        'shell.Run Chr(34) & files.BuildPath(folder, "byow_native.exe") & Chr(34), 1, False\r\n').encode("utf-16")
    files["请先阅读.txt"]=("""花神遗迹 · Windows x64 课程试玩包
完整解压 ZIP 后双击根目录唯一的启动入口「启动游戏.vbs」，只出现游戏窗口。不要只复制启动文件，也不要在压缩软件预览中启动。
支持 Windows 10/11 x64，显卡需支持 OpenGL 3.3。无需安装 Java、Python、IDE、编译器，运行无需联网。
开始游戏→选关→出发。WASD/方向移动，空格普攻，单按 Shift 松开大招，Shift+方向跳跃，Esc 暂停，M 声音，F1 帮助。先点目标，再点同一格自动走，再点目标或按方向键停止。首页 B 算法演示，Tab 切页，左右分步，Enter 看结果。
第五至八关在出发说明中透露首领身份。八个不同关卡全部通关后解锁完整绘本；结算后从第一页阅读，也可在四季花径重读。完整故事不会在前期出现。
程序文件夹内为 exe、六个 DLL、assets 与 licenses，请保留完整。进度存在当前用户本地应用数据中。
源码核查中为 C++ 源码、测试与构建说明；重建前将程序/assets 复制进源码核查目录，再按 README.md 编译。
manifest.json 记录每个文件的 SHA-256。首次构建需联网获取 SFML，试玩不需要。
""").encode("utf-8-sig")
    files["manifest.json"]=json.dumps({"limit_bytes":LIMIT,"files":{n:{"bytes":len(d),"sha256":hashlib.sha256(d).hexdigest()} for n,d in files.items()}},ensure_ascii=False,indent=2).encode("utf8")
    assert not any(n.endswith((".java",".class",".jar",".pdf")) for n in files)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    tmp=a.output.with_suffix(".zip.tmp")
    with zipfile.ZipFile(tmp,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for n,d in files.items(): z.writestr("花神遗迹/"+n,d)
    with zipfile.ZipFile(tmp) as z:
        if z.testzip(): raise RuntimeError("ZIP integrity failed")
    size=tmp.stat().st_size
    if size>=LIMIT: raise RuntimeError(f"Over 100 MB: {size/1e6:.2f} MB")
    tmp.replace(a.output)
    print(f"{a.output}\n{len(files)} files; ZIP {size/1e6:.2f} MB ({size/1024**2:.2f} MiB); raw {sum(map(len,files.values()))/1e6:.2f} MB")
if __name__=="__main__": main()
