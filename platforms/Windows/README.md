# Windows

日常试玩只需双击启动游戏.vbs，仅显示游戏窗口；这是平台目录唯一的启动入口。交付包亦只保留此入口，底层 exe、DLL、素材及许可位于程序文件夹。
首页按 B 进入遗迹研习，Tab 切换连通图与寻路对照；局内「看原理」会暂停游戏。地图首点选目标，再点同一格自动走，再点目标可停止，E 不再启停自动走。

## C++ 原生版

源码构建需要 CMake 3.24+、Git 和 C++17 编译器。在仓库根目录配置并构建：

```sh
cmake -S . -B build-native -G Ninja -DCMAKE_CXX_COMPILER=g++
cmake --build build-native --config Release
cmake --install build-native --prefix platforms/Windows/Native
```

首次配置会获取 SFML 3.0.2。安装后双击启动游戏.vbs，无需 Java、Python 或 IDE。

首页可查看玩法帮助、选择角色或进入四季迷宫。每关在「出发」后开始倒计时，拾取时钟延长 30 秒。收集四朵花并抵达出口后，选关地图的花朵会恢复颜色，进度保存到当前 Windows 用户。游玩时按 Tab 切换全图与跟随镜头，按 M 切换声音。

## 课程交付

运行 python package_submission.py，生成包含程序、源码、测试和许可的 Windows ZIP，强制小于 100 MB。

启动游戏.vbs 只启动 C++ 原生版；未安装时提示按根目录 README.md 构建。

请完整解压课程 ZIP，再双击其中启动游戏.vbs。Windows x64 原生程序无需 JDK、Python 或编译器。请保留完整程序文件夹。
