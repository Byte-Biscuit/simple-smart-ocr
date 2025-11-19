# -*- mode: python ; coding: utf-8 -*-
import sys
import os
from pathlib import Path
from PyInstaller.utils.hooks import collect_submodules, collect_data_files, collect_dynamic_libs

# Read version from pyproject.toml
version = "1.0.0"  # Default fallback
try:
    import tomllib
    pyproject_path = Path('pyproject.toml')
    if pyproject_path.exists():
        with open(pyproject_path, 'rb') as f:
            data = tomllib.load(f)
            version = data.get('project', {}).get('version', '1.0.0')
except Exception:
    pass

# Source file path
main_script = 'src/main/simple_smart_ocr.py'
src_path = Path('src/main')
ui_path = src_path / 'ui'
assets_path = src_path / 'assets'
i18n_path = src_path / 'i18n'/'translations'

# Collect all necessary data files
datas = []

# Add version file
version_file = Path('_version.txt')
version_file.write_text(version)
datas.append((str(version_file), '.'))

# UI resource files (QSS, icons, UI files, etc.)
if ui_path.exists():
    for ui_file in ui_path.rglob('*'):
        if ui_file.is_file() and not ui_file.name.endswith(('.py', '.pyc')):
            relative_path = ui_file.relative_to(src_path.parent)
            datas.append((str(ui_file), str(relative_path.parent)))

# Assets resource files (icons, images, etc.)
if assets_path.exists():
    for asset_file in assets_path.rglob('*'):
        if asset_file.is_file():
            relative_path = asset_file.relative_to(src_path.parent)
            datas.append((str(asset_file), str(relative_path.parent)))
# Internationalization resource files (translation files)
if i18n_path.exists():
    for translation_file in i18n_path.rglob('*.json'):
        relative_path = translation_file.relative_to(src_path.parent)
        datas.append((str(translation_file), str(relative_path.parent)))

# Streamlined PySide6 data collection - only include necessary files
try:
    # Only collect PySide6 core resources, exclude debug files and unnecessary plugins
    pyside6_datas = collect_data_files('PySide6', excludes=[
        '**/*.pdb',           # Debug files
        '**/debug/**',        # Debug directories
        '**/plugins/designer/**',  # Designer plugins
        '**/plugins/qmltooling/**',  # QML tools
        '**/plugins/sceneparsers/**',  # 3D scene parsers
        '**/plugins/geometryloaders/**',  # 3D geometry loaders
        '**/plugins/renderers/**',  # 3D renderers
        '**/plugins/renderplugins/**',  # Render plugins
        '**/plugins/webview/**',  # WebView plugins
        '**/plugins/multimedia/**',  # Multimedia plugins (if not needed)
        '**/plugins/mediaservice/**',  # Media service plugins
        '**/plugins/audio/**',  # Audio plugins (if not needed)
        '**/plugins/video/**',  # Video plugins (if not needed)
        '**/plugins/gamepads/**',  # Gamepad plugins
        '**/plugins/sensors/**',  # Sensor plugins
        '**/plugins/location/**',  # Location plugins
        '**/plugins/positioning/**',  # Positioning plugins
        '**/translations/qtwebengine_locales/**',  # WebEngine translations
        '**/resources/qtwebengine_**',  # WebEngine resources
        '**/qml/**',  # QML files (if not using QML)
    ])
    datas.extend(pyside6_datas)
except:
    pass

# Use officially recommended method to collect pyzbar related files
try:
    pyzbar_datas = collect_data_files('pyzbar')
    datas.extend(pyzbar_datas)
    
    pyzbar_binaries = collect_dynamic_libs('pyzbar')
    binaries = list(pyzbar_binaries)
except:
    # If failed, use backup method
    binaries = find_pyzbar_dlls()

# Streamlined OpenCV data collection, only collect necessary files
try:
    cv2_datas = collect_data_files('cv2', includes=['**/*.xml'])  # Only collect configuration files
    datas.extend(cv2_datas)
except:
    pass

# Find and add pyzbar DLL files
def find_pyzbar_dlls():
    binaries = []
    try:
        import pyzbar
        pyzbar_path = Path(pyzbar.__file__).parent
        
        # Find all DLL files
        for dll_file in pyzbar_path.glob('*.dll'):
            binaries.append((str(dll_file), 'pyzbar'))
            
        # Also search for DLLs in subdirectories
        for dll_file in pyzbar_path.rglob('*.dll'):
            rel_path = dll_file.relative_to(pyzbar_path)
            binaries.append((str(dll_file), f'pyzbar/{rel_path.parent}'))
            
    except ImportError:
        pass
    return binaries

# Get binary files
try:
    binaries = list(collect_dynamic_libs('pyzbar'))
except:
    binaries = find_pyzbar_dlls()

# Hidden import modules (streamlined version)
hiddenimports = [
    # PySide6 related
    'PySide6.QtCore',
    'PySide6.QtGui', 
    'PySide6.QtWidgets',
    'shiboken6',
    
    # OCR related
    'cv2',
    'PIL',
    'PIL.Image',
    
    # QR code recognition related
    'pyzbar',
    'pyzbar.pyzbar',
    'pyzbar.wrapper',
    'pyzbar.zbar_library',
    
    # Basic modules
    'pathlib',
    'logging',
]

# Collect submodules (only collect necessary ones)
try:
    pyzbar_submodules = collect_submodules('pyzbar')
    hiddenimports.extend(pyzbar_submodules)
except:
    pass

# Exclude unnecessary modules to reduce size (extended version)
excludes = [
    # UI frameworks
    'tkinter',
    'PyQt5',
    'PyQt6',
    'tkinter.ttk',
    
    # Large PySide6 modules, usually not needed for OCR applications
    'PySide6.QtWebEngine',
    'PySide6.QtWebEngineCore',
    'PySide6.QtWebEngineWidgets',
    'PySide6.QtWebChannel',
    'PySide6.QtQml',
    'PySide6.QtQuick',
    'PySide6.QtQuickWidgets',
    'PySide6.QtQuickControls2',
    'PySide6.Qt3DCore',
    'PySide6.Qt3DRender',
    'PySide6.Qt3DInput',
    'PySide6.Qt3DLogic',
    'PySide6.Qt3DAnimation',
    'PySide6.Qt3DExtras',
    'PySide6.QtCharts',
    'PySide6.QtDataVisualization',
    'PySide6.QtGraphs',
    'PySide6.QtMultimedia',
    'PySide6.QtMultimediaWidgets',
    'PySide6.QtOpenGL',
    'PySide6.QtOpenGLWidgets',
    'PySide6.QtPdf',
    'PySide6.QtPdfWidgets',
    'PySide6.QtPositioning',
    'PySide6.QtLocation',
    'PySide6.QtSensors',
    'PySide6.QtSerialPort',
    'PySide6.QtSql',
    'PySide6.QtTest',
    'PySide6.QtUiTools',
    'PySide6.QtWebSockets',
    'PySide6.QtRemoteObjects',
    'PySide6.QtScxml',
    'PySide6.QtStateMachine',
    'PySide6.QtConcurrent',
    'PySide6.QtHelp',
    'PySide6.QtDesigner',
    'PySide6.QtAxContainer',  # Windows only
    
    # Large machine learning libraries (if not needed)
    'torch',
    'torchvision',
    'tensorflow',
    'sklearn',
    'scipy',
    'sympy',
    
    # Visualization libraries
    'matplotlib',
    'seaborn',
    'plotly',
    'bokeh',
    
    # Development tools
    'IPython',
    'jupyter',
    'notebook',
    'pytest',
    'unittest',
    'doctest',
    'pdb',
    'cProfile',
    
    # Audio/video processing
    'pyglet',
    'pygame',
    'moviepy',
    
    # Web frameworks
    'flask',
    'django',
    'dash',
    'aiohttp',
    'websockets',
    
    # Data processing (if not needed)
    'pandas',
    'numpy.f2py',  # Fortran interface
    'numpy.distutils',
    
    # Database libraries
    'sqlite3',
    'sqlalchemy',
    'psycopg2',
    'pymongo',
    
    # XML processing
    'lxml',
    'xml.etree.cElementTree',
    
    # Network
    'requests_oauthlib',
    'cryptography.hazmat',
]

block_cipher = None

a = Analysis(
    [main_script],
    pathex=[str(src_path)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={
        # Optimize PySide6 configuration
        'PySide6': {
            'plugins': [
                # Only include necessary plugins
                'platforms',  # Platform plugins (Windows, etc.)
                'imageformats',  # Image format plugins (PNG, JPEG, etc.)
                'iconengines',  # Icon engines
                'styles',  # UI styles
            ],
            'exclude_plugins': [
                # Exclude these large plugin categories
                'designer',
                'qmltooling',
                'sceneparsers',
                'geometryloaders',
                'renderers',
                'renderplugins',
                'webview',
                'multimedia',
                'mediaservice',
                'audio',
                'video',
                'gamepads',
                'sensors',
                'location',
                'positioning',
            ]
        },
        'cv2': {
            'excludes': ['opencv_videoio_*']  # Exclude unnecessary OpenCV video modules
        }
    },
    runtime_hooks=[],
    excludes=excludes,
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
    optimize=2,  # Python bytecode optimization level (0, 1, 2)
)

# Filter out unnecessary binary files to further reduce size
a.binaries = [x for x in a.binaries if not any([
    'Qt3D' in x[0],
    'QtWebEngine' in x[0],
    'QtQml' in x[0],
    'QtQuick' in x[0],
    'QtCharts' in x[0],
    'QtDataVisualization' in x[0],
    'QtMultimedia' in x[0] and 'QtMultimediaWidgets' not in x[0],
    'QtPdf' in x[0],
    'QtPositioning' in x[0],
    'QtLocation' in x[0],
    'QtSensors' in x[0],
    'QtSerialPort' in x[0],
    'QtWebSockets' in x[0],
    'qml' in x[0].lower() and 'plugins' in x[0].lower(),
])]

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    [],
    [],
    name='SimpleSmartOCR',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Set to True to see debug info, change to False for release
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(ui_path / 'logo.ico') if (ui_path / 'logo.ico').exists() else None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[
        # Exclude some files that are not suitable for compression
        '*.dll',
        '*.pyd',
        '*.so',
        # PySide6 related files are usually not suitable for UPX compression
        'Qt*.dll',
        'PySide6*.dll',
        'shiboken6*.dll',
    ],
    name='SimpleSmartOCR'
)
