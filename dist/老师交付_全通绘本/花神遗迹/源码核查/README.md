# 花神遗迹 · C++ 数据结构大作业

C++17 与 SFML 3.0.2 实现离线桌面游戏，参考 CS61B BYOW 的世界生成思路。

## Windows 试玩

课程 ZIP 完整解压后，只需双击根目录唯一的启动游戏.vbs。程序文件夹内包含 exe、DLL 和 assets，请保留完整。
要求 Windows 10/11 x64，显卡支持 OpenGL 3.3。无需安装 JDK、Python 或编译器，无需联网。
开发仓库安装后双击 platforms/Windows/启动游戏.vbs。
开始游戏 → 四季花径选关 → 出发。WASD/方向移动，空格普攻，单按 Shift 松开大招，Shift 加方向跳跃，Esc 暂停，M 声音，F1 帮助。完整规则见游戏交接说明.md。

## 构建与测试

需要 CMake 3.24+、Git、C++17 编译器，首次配置联网获取固定版本 SFML。

    cmake -S . -B build-native -DCMAKE_BUILD_TYPE=Release
    cmake --build build-native --config Release
    ctest --test-dir build-native -C Release --output-on-failure
    cmake --install build-native --config Release --prefix platforms/Windows/Native

Windows 可加 -G Ninja -DCMAKE_CXX_COMPILER=g++。python run.py 也可配置构建启动。
python tests/verify.py 仅构建运行 C++ 核心与会话测试。
macOS 需原生编译，尚未进行实机验证。

## 课程交付

安装后执行 python package_submission.py，生成 dist/花神遗迹_Windows_程序与源码.zip。
包含程序、六个 DLL、完整素材、许可、C++ 源码与测试。强制小于 100,000,000 字节。
排除 Git 历史、缓存、概念图、PDF、个人进度、重复旧程序。
包内只放一份程序/assets，重新编译时将其复制到源码核查根目录。

## 数据结构

src/structures.hpp：并查集、循环队列、二叉最小堆。
src/engine.hpp：Kruskal 房间图、BFS/Dijkstra/A* 与核心游戏规则。
src/session.hpp：机关、计时、武器与首领。
src/native：原生界面和声音。tests：参考算法和会话验证。
BFS 优化步数，Dijkstra/A* 优化带权代价，实际移动另查动态敌人。
assets 为运行资源，tools 为素材工具，licenses 与 THIRD_PARTY.md 为来源许可。

## 算法演示和自动行走

首页遗迹研习或 B，观察 Kruskal/并查集与 BFS、Dijkstra、A* 的真实过程。Tab 切页、左右分步、Enter 看结果、1/2/3 切算法。局内看原理暂停计时，Esc 返回暂停页。鼠标首点目标看路线，再点同一格自动走，再点或按方向停下。
Windows 统一使用启动游戏.vbs，只出现游戏窗口，其他运行文件位于程序子目录。

## 故事绘本

第一至四关不插入剧情页。第五至八关只在准备页展示首领立绘、姓名和简短背景。
八个不同的预设关卡全部通关，才解锁完整十五页绘本《花名册》。最后一关结算后从第一页连续阅读，涵盖花都往事、首领经历和终章。Esc 可以关闭，四季花径可随时重读。旧存档八关全通后也直接解锁。不需要按顺序通关，自定义地图不计入八关进度。
