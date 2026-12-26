# -*- mode: python ; coding: utf-8 -*-
"""Linux 单文件精确打包 spec。

PyQt5 5.15.19 pip wheel 的 Qt 前缀被 hook 误判为 /usr/bin，导致：
  1) platforms 插件没被收集；2) --collect-all 会混入双份 Qt 库引发段错误。
本 spec 自行收集 wheel 内完整的 Qt5/lib 与 Qt5/plugins，并过滤 hook
重复加入的顶层 libQt5*.so，配合 runtime hook 指定插件目录。
"""
import os
import glob
import PyQt5

QT5 = os.path.join(os.path.dirname(PyQt5.__file__), "Qt5")

extra_binaries = []
for so in glob.glob(os.path.join(QT5, "lib", "*.so*")):
    if os.path.isfile(so) and not os.path.islink(so):
        extra_binaries.append((so, os.path.join("PyQt5", "Qt5", "lib")))
for sub in ("platforms", "xcbglintegrations", "styles", "imageformats"):
    for so in glob.glob(os.path.join(QT5, "plugins", sub, "*.so")):
        extra_binaries.append((so, os.path.join("PyQt5", "Qt5", "plugins", sub)))

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=extra_binaries,
    datas=[('resources', 'resources')],
    hiddenimports=['pkgutil'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=['pyi_runtime_qt.py'],
    excludes=[],
    noarchive=False,
    optimize=0,
)

# 去掉 Qt hook 塞进来的顶层重复 Qt 库（保留 wheel 的 Qt5/lib 那一套）
a.binaries = TOC([(n, p, t) for (n, p, t) in a.binaries
                  if not (t == 'BINARY' and os.path.basename(n).startswith('libQt5')
                          and '/' not in n)])

pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='ScreenPen',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
