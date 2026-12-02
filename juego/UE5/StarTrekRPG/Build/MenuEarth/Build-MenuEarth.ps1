[CmdletBinding()]
param(
    [string] $EngineRoot = 'C:/Program Files/Epic Games/UE_5.8',
    [string] $WorkDir
)

$ErrorActionPreference = 'Stop'
$projectDir = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$repo = (Resolve-Path (Join-Path $projectDir '../../..')).Path
$project = Join-Path $projectDir 'StarTrekRPG.uproject'
$destination = Join-Path $projectDir 'Content/Menu/Earth'
if (Test-Path -LiteralPath $destination) {
    throw "Destination already exists: $destination. Move the previous generated packages aside with Unreal closed before rebuilding."
}

$version = Get-Content -Raw -LiteralPath (Join-Path $EngineRoot 'Engine/Build/Build.version') | ConvertFrom-Json
if (($version.MajorVersion, $version.MinorVersion, $version.PatchVersion -join '.') -ne '5.8.4') {
    throw 'Select Unreal Engine 5.8.4.'
}

if (-not $WorkDir) {
    $run = Get-Date -Format 'yyyyMMdd-HHmmss-fff'
    $WorkDir = Join-Path $repo "laboratorios/menu/MENU-06-P03-I01/build-$run"
}
$WorkDir = [IO.Path]::GetFullPath($WorkDir)
$lab = [IO.Path]::GetFullPath((Join-Path $repo 'laboratorios'))
if (-not $WorkDir.StartsWith($lab + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Place WorkDir under the repository laboratorios directory.'
}
New-Item -ItemType Directory -Force -Path $WorkDir, "$WorkDir/tmp" | Out-Null
$oldWorkDir = $env:MENU_EARTH_WORK
$oldTemp = $env:TEMP
$oldTmp = $env:TMP
$oldDDC = [Environment]::GetEnvironmentVariable('UE-LocalDataCachePath', 'Process')
try {
    $env:MENU_EARTH_WORK = $WorkDir
    $env:TEMP = "$WorkDir/tmp"
    $env:TMP = $env:TEMP
    [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath', "$WorkDir/ddc", 'Process')
    $editor = Join-Path $EngineRoot 'Engine/Binaries/Win64/UnrealEditor-Cmd.exe'
    $log = Join-Path $WorkDir 'build.log'
    & $editor $project -run=pythonscript "-Script=$PSScriptRoot/BuildMenuEarth.py" `
        '-EnablePlugins=PythonScriptPlugin,EditorScriptingUtilities' -nullrhi `
        -unattended -nop4 -NoZenAutoLaunch -ddc=NoZenLocalFallback "-UserDir=$WorkDir/user" "-AbsLog=$log"
    $exitCode = $LASTEXITCODE
    $map = Join-Path $destination 'L_MenuEarth.umap'
    if ($exitCode -ne 0 -or -not (Test-Path -LiteralPath $map)) {
        throw "Unreal did not generate the map (exit code $exitCode). See $log"
    }
}
finally {
    $env:MENU_EARTH_WORK = $oldWorkDir
    $env:TEMP = $oldTemp
    $env:TMP = $oldTmp
    [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath', $oldDDC, 'Process')
}
