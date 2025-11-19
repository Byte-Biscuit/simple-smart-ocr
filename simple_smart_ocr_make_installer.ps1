# Simple Smart OCR - PyInstaller Builder (PowerShell)
# Encoding: UTF-8

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Simple Smart OCR - PyInstaller Builder" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Define directory paths
$DistDir = "dist"
$BuildDir = "build"
$SpecFile = "simple_smart_ocr.spec"
$AppName = "SimpleSmartOCR"

# Extract version from pyproject.toml
Write-Host "Reading version from pyproject.toml..." -ForegroundColor Yellow
$AppVersion = "1.0.0"  # Default fallback
try {
    $PyProjectContent = Get-Content "pyproject.toml" -Raw
    if ($PyProjectContent -match 'version\s*=\s*"([^"]+)"') {
        $AppVersion = $Matches[1]
        Write-Host "Version: $AppVersion" -ForegroundColor Green
    } else {
        Write-Host "WARNING: Could not parse version from pyproject.toml, using default $AppVersion" -ForegroundColor Yellow
    }
} catch {
    Write-Host "WARNING: Could not read pyproject.toml, using default version $AppVersion" -ForegroundColor Yellow
}
Write-Host ""

# Check if spec file exists
if (-not (Test-Path $SpecFile)) {
    Write-Host "ERROR: Spec file not found: $SpecFile" -ForegroundColor Red
    Write-Host "Please make sure the spec file exists in the current directory." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if Python is available
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $PythonVersion = python --version 2>&1
    Write-Host "Found: $PythonVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if PyInstaller is available
Write-Host "Checking PyInstaller installation..." -ForegroundColor Yellow
try {
    $PyInstallerVersion = pyinstaller --version 2>&1
    Write-Host "Found: PyInstaller $PyInstallerVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: PyInstaller is not installed" -ForegroundColor Red
    Write-Host "Please install it with: pip install pyinstaller" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host ""

# Clean build directories
Write-Host "Checking and cleaning build directories..." -ForegroundColor Yellow

if (Test-Path $DistDir) {
    Write-Host "Deleting directory: $DistDir" -ForegroundColor Yellow
    try {
        Remove-Item -Path $DistDir -Recurse -Force -ErrorAction Stop
        Write-Host "Successfully deleted: $DistDir" -ForegroundColor Green
    } catch {
        Write-Host "ERROR: Failed to delete $DistDir" -ForegroundColor Red
        Write-Host $_.Exception.Message -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
}

if (Test-Path $BuildDir) {
    Write-Host "Deleting directory: $BuildDir" -ForegroundColor Yellow
    try {
        Remove-Item -Path $BuildDir -Recurse -Force -ErrorAction Stop
        Write-Host "Successfully deleted: $BuildDir" -ForegroundColor Green
    } catch {
        Write-Host "ERROR: Failed to delete $BuildDir" -ForegroundColor Red
        Write-Host $_.Exception.Message -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
}
Write-Host ""

# Execute PyInstaller
Write-Host "Starting PyInstaller build..." -ForegroundColor Cyan
Write-Host "Command: pyinstaller `"$SpecFile`" --distpath `"$DistDir`" --workpath `"$BuildDir`" --clean --noconfirm" -ForegroundColor Gray
Write-Host ""

try {
    $process = Start-Process -FilePath "pyinstaller" -ArgumentList "`"$SpecFile`"", "--distpath", "`"$DistDir`"", "--workpath", "`"$BuildDir`"", "--clean", "--noconfirm" -NoNewWindow -Wait -PassThru
    
    if ($process.ExitCode -ne 0) {
        throw "PyInstaller exited with code $($process.ExitCode)"
    }
    
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "BUILD SUCCESSFUL!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "Output directory: $DistDir" -ForegroundColor Cyan
    Write-Host ""
    
    # Show generated files
    $AppPath = Join-Path $DistDir $AppName
    if (Test-Path $AppPath) {
        Write-Host "Generated files:" -ForegroundColor Yellow
        Get-ChildItem -Path $AppPath | ForEach-Object { Write-Host "  - $($_.Name)" -ForegroundColor Gray }
    }
    
    Write-Host ""
    Write-Host "Creating release package..." -ForegroundColor Cyan
    $ZipName = "simple-smart-ocr-v$AppVersion.zip"
    $ZipPath = Join-Path $DistDir $ZipName
    
    try {
        # Remove existing zip if present
        if (Test-Path $ZipPath) {
            Remove-Item -Path $ZipPath -Force
        }
        
        # Create zip archive
        Compress-Archive -Path $AppPath -DestinationPath $ZipPath -Force
        Write-Host "Successfully created: $ZipPath" -ForegroundColor Green
        
        # Show zip file size
        $ZipSize = (Get-Item $ZipPath).Length / 1MB
        Write-Host "Package size: $([math]::Round($ZipSize, 2)) MB" -ForegroundColor Gray
    } catch {
        Write-Host "WARNING: Failed to create zip package" -ForegroundColor Yellow
        Write-Host $_.Exception.Message -ForegroundColor Yellow
        Write-Host "You can manually compress $AppPath to create the release package" -ForegroundColor Yellow
    }
    
    # Clean up temporary version file if exists
    $TempVersionFile = "_version.txt"
    if (Test-Path $TempVersionFile) {
        Remove-Item -Path $TempVersionFile -Force -ErrorAction SilentlyContinue
        Write-Host "Cleaned up temporary file: $TempVersionFile" -ForegroundColor Gray
    }
    
    Write-Host ""
    Write-Host "You can now run the application from: $AppPath\" -ForegroundColor Cyan
    Write-Host "Release package: $ZipPath" -ForegroundColor Cyan
    Write-Host ""
    
} catch {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "BUILD FAILED!" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "Error: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host ""
    Write-Host "Check the error messages above for details." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Read-Host "Press Enter to exit"
