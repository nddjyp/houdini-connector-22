# Generate .lib from .dll using dumpbin + lib.exe
# Usage: powershell -ExecutionPolicy Bypass -File gen_lib.ps1

param(
    [Parameter(Mandatory=$true)][string]$DllPath,
    [string]$OutDir = "C:\Users\xushaojun\Documents\houdini-connector-22\_build\generated-libs"
)

$libDir = "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64"
$dumpbin = Join-Path $libDir "dumpbin.exe"
$libexe  = Join-Path $libDir "lib.exe"

if (-not (Test-Path $DllPath)) { Write-Error "DLL not found: $DllPath"; exit 1 }

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

$name = [System.IO.Path]::GetFileNameWithoutExtension($DllPath)
$defPath = Join-Path $OutDir "$name.def"
$libPath = Join-Path $OutDir "$name.lib"

# Run dumpbin and capture text
$txt = & $dumpbin /EXPORTS $DllPath 2>&1 | Out-String
$lines = $txt -split "`r?`n"

# Lines like: "          1    0 003B8510 omniClientAddBookmark"
# NOTE: dumpbin prints the hint column in HEX, so the second token may be A-F.
$exports = @()
foreach ($line in $lines) {
    # ordinal  hint(hex)  RVA(hex)   name
    if ($line -match '^\s*\d+\s+[0-9A-F]+\s+[0-9A-F]+\s+(\S+)\s*$') {
        $sym = $matches[1]
        if ($sym -and $sym -notmatch '\(') {
            $exports += $sym
        }
    }
}

if ($exports.Count -eq 0) {
    Write-Error "No exports found in $DllPath"
    exit 2
}

# Write .def
$def = "LIBRARY $name`r`nEXPORTS`r`n"
foreach ($e in $exports) { $def += "    $e`r`n" }
[System.IO.File]::WriteAllText($defPath, $def, [System.Text.Encoding]::ASCII)

Write-Host "Wrote $defPath with $($exports.Count) exports"

# Run lib.exe /DEF to make the .lib (and .exp)
Push-Location $OutDir
$rc = & $libexe /DEF:"$name.def" /MACHINE:X64 /OUT:"$name.lib" /NOLOGO 2>&1
Pop-Location
$rc | Out-String | Write-Host

if (Test-Path $libPath) {
    $size = (Get-Item $libPath).Length
    Write-Host "OK: $libPath ($size bytes)"
} else {
    Write-Error "Failed to generate $libPath"
    exit 3
}
