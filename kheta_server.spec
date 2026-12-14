# PyInstaller spec for Kheta Server (console program, one folder). Build:  py -m PyInstaller --noconfirm kheta_server.spec
import os

HERE = os.path.abspath(SPECPATH)
EXCLUDE = ['tkinter', 'unittest', 'pydoc', 'doctest', 'xmlrpc', 'lib2to3', 'PySide6', 'comtypes', 'pycaw', 'bleak', 'winrt',
           'hid', 'numpy', 'PIL']

a = Analysis([os.path.join(HERE, 'kheta_server.py')], pathex=[HERE], excludes=EXCLUDE, optimize=2)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='kheta-server', console=True, upx=False,
          icon=os.path.join(HERE, 'kheta.ico'))
coll = COLLECT(exe, a.binaries, a.datas, name='Kheta Server', upx=False)
