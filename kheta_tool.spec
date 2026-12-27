# PyInstaller spec for Kheta Tool.
# One-folder build (used by the installer): starts ~3x faster than a one-file exe because nothing has to be
# unpacked to a temp folder at every start. Qt parts the app never uses are left out.
# Build:  py -m PyInstaller --noconfirm kheta_tool.spec      (or run build.ps1, which also makes the installer)
import os
# the modules inside the exe are stored, not packed: the installer's LZMA packs them much better together, and the
# program has nothing to unpack when it starts (read when the PyInstaller writers are first loaded)
os.environ['PYINSTALLER_ZLIB_COMPRESSION_LEVEL'] = '0'
import PyInstaller.archive.writers as _writers
_writers.ZlibArchiveWriter._COMPRESSION_LEVEL = 0
_writers.CArchiveWriter._COMPRESSION_LEVEL = 0
from PyInstaller.utils.hooks import collect_submodules

HERE = os.path.abspath(SPECPATH)

# (ssl stays: updates and add-on downloads use HTTPS)
EXCLUDE_MODULES = ['tkinter', 'unittest', 'pydoc', 'doctest', 'xmlrpc', 'lib2to3',
                   'setuptools', 'pkg_resources', '_distutils_hack', 'packaging', 'comtypes.test',
                   'PySide6.QtNetwork', 'PySide6.QtQml', 'PySide6.QtQuick', 'PySide6.QtOpenGL',
                   'PySide6.QtPdf', 'PySide6.QtSvg', 'PySide6.QtDBus']

# Qt binaries/plugins that are pulled in but not needed (vector UI, no QML/OpenGL/network/images)
DROP = ('opengl32sw.dll', 'qt6quick', 'qt6qml', 'qt6pdf', 'qt6opengl', 'qt6network', 'qt6svg', 'qt6virtualkeyboard', 'platforminputcontexts',
        'qdirect2d', 'qoffscreen', 'qminimal', '\\imageformats\\', '/imageformats/',
        '\\translations\\', '/translations/', '\\networkinformation\\', '\\tls\\', '\\generic\\', '\\iconengines\\')


def keep(entry):
    name = (entry[0] + '|' + entry[1]).lower()
    if 'imageformats' in name and ('qjpeg' in name or 'qwebp' in name):     # own background picture, song covers
        return True
    return not any(d in name for d in DROP)


a = Analysis(
    [os.path.join(HERE, 'kheta_tool.py')],
    pathex=[HERE],
    # controllers: SDL 3 (build.ps1 fetches it) and the button layouts of SDL_GameControllerDB
    binaries=[(os.path.join(HERE, 'installer', 'vendor', 'sdl', 'SDL3.dll'), '.')],
    datas=[(os.path.join(HERE, 'data', 'gamecontrollerdb.txt'), '.')],
    hiddenimports=collect_submodules('comtypes', filter=lambda n: not n.startswith('comtypes.test')) + collect_submodules('bleak.backends.winrt') + collect_submodules('winrt'),
    excludes=EXCLUDE_MODULES,
    optimize=2,
)
a.binaries = [b for b in a.binaries if keep(b)]
a.datas = [d for d in a.datas if keep(d)]

pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True,
    name='Kheta Tool',
    icon=os.path.join(HERE, 'kheta.ico'),
    version=os.path.join(HERE, 'installer', 'version_info.txt'),
    console=False,
    upx=False,
)
coll = COLLECT(exe, a.binaries, a.datas, name='Kheta Tool', upx=False)
