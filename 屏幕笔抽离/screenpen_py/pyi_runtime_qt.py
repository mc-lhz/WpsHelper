# -*- coding: utf-8 -*-
"""PyInstaller runtime hook：让冻结程序找到随包携带的 Qt 平台插件。"""
import os
import sys

if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
    plugins = os.path.join(sys._MEIPASS, 'PyQt5', 'Qt5', 'plugins')
    os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = os.path.join(plugins, 'platforms')
    os.environ['QT_PLUGIN_PATH'] = plugins
