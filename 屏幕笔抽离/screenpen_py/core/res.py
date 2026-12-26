# -*- coding: utf-8 -*-
"""资源根目录解析：兼容源码运行与 PyInstaller onefile 冻结运行。

源码运行时 __file__ 指向 core/res.py，resources 在其上级目录；
PyInstaller onefile 时 __file__ 位于虚拟的 _MEIPASS/core/ 下（该目录实际不存在），
资源被解压到 sys._MEIPASS/resources，必须直接从 _MEIPASS 取，否则 os.path
的 '..' 解析会因中间目录不存在而报 ENOENT。
"""
import os
import sys


def res_root():
    """返回 resources 目录的绝对路径。"""
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, "resources")
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "resources"))


def res_path(*parts):
    return os.path.join(res_root(), *parts)
