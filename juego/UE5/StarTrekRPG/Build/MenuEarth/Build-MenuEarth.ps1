[CmdletBinding()]
param(
    [string] $EngineRoot = 'C:/Program Files/Epic Games/UE_5.9',
    [string] $WorkDir,
    [ValidateSet('I01', 'I02')][string] $Iteration = 'I01'
)

$ErrorActionPreference = 'Stop'
$projectDir = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$repo = (Resolve-Path (Join-Path $projectDir '../../..')).Path
$project = Join-Path $projectDir 'StarTrekRPG.uproject'
$destination = Join-Path $projectDir 'Content/Menu/Earth'
$hasEarth = Test-Path -LiteralPath $destination
if ($Iteration -eq 'I01' -and $hasEarth) {
    throw "Destination already exists: $destination. Move the previous generated packages aside with Unreal closed before rebuilding."
}
if ($Iteration -eq 'I02' -and $hasEarth) {
    if (!(Test-Path -LiteralPath "$destination/L_MenuEarth.umap") -or
        !(Test-Path -LiteralPath "$destination/BP_MenuEarth.uasset") -or
        (Test-Path -LiteralPath "$destination/T_MenuSky_Stars.uasset")) {
        throw 'I02 expects an I01 scene. Set aside incomplete or previously upgraded packages with Unreal closed.'
    }
}

$version = Get-Content -Raw -LiteralPath (Join-Path $EngineRoot 'Engine/Build/Build.version') | ConvertFrom-Json
if (($version.MajorVersion, $version.MinorVersion, $version.PatchVersion -join '.') -ne '5.9.0') {
    throw 'Select Unreal Engine 5.9.0.'
}

if (-not $WorkDir) {
    $run = Get-Date -Format 'yyyyMMdd-HHmmss-fff'
    $WorkDir = Join-Path $repo "laboratorios/menu/MENU-06-P03-$Iteration/build-$run"
}
$WorkDir = [IO.Path]::GetFullPath($WorkDir)
$lab = [IO.Path]::GetFullPath((Join-Path $repo 'laboratorios'))
if (-not $WorkDir.StartsWith($lab + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Place WorkDir under the repository laboratorios directory.'
}
New-Item -ItemType Directory -Force -Path $WorkDir, "$WorkDir/tmp" | Out-Null
if ($Iteration -eq 'I02' -and $hasEarth) {
    $backup = Join-Path $WorkDir 'recovery-i01'
    if (Test-Path -LiteralPath $backup) {
        throw "Recovery directory already exists: $backup"
    }
    New-Item -ItemType Directory -Path $backup | Out-Null
    Copy-Item -LiteralPath $destination -Destination $backup -Recurse
    $manifest = @(Get-ChildItem -LiteralPath $destination -File -Recurse | ForEach-Object {
        $relative = $_.FullName.Substring($destination.Length + 1)
        $hash = (Get-FileHash -LiteralPath $_.FullName).Hash
        if ($hash -ne (Get-FileHash -LiteralPath (Join-Path "$backup/Earth" $relative)).Hash) {
            throw "Recovery copy differs: $relative"
        }
        [pscustomobject]@{ Path = $relative; Bytes = $_.Length; SHA256 = $hash }
    })
    $manifest | ConvertTo-Json | Set-Content -LiteralPath "$backup/manifest.json"
}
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
    $script = if ($Iteration -eq 'I02') { 'BuildMenuEarthI02.py' } else { 'BuildMenuEarth.py' }
    $marker = if ($Iteration -eq 'I02') { 'MENU_EARTH_I02_GENERATED' } else { 'MENU_EARTH_GENERATED' }
    & $editor $project -run=pythonscript "-Script=$PSScriptRoot/$script" `
        '-EnablePlugins=PythonScriptPlugin,EditorScriptingUtilities,Cascade' -nullrhi `
        -unattended -nop4 '-ddc=(InstalledProjectPak,InstalledEnginePak,ZenLocal)' "-UserDir=$WorkDir/user" "-AbsLog=$log"
    $exitCode = $LASTEXITCODE
    $map = Join-Path $destination 'L_MenuEarth.umap'
    if ($exitCode -ne 0 -or !(Test-Path -LiteralPath $map) -or
        !(Select-String -Quiet -SimpleMatch -Pattern $marker -LiteralPath $log)) {
        throw "Unreal did not generate the map (exit code $exitCode). See $log"
    }
}
finally {
    $env:MENU_EARTH_WORK = $oldWorkDir
    $env:TEMP = $oldTemp
    $env:TMP = $oldTmp
    [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath', $oldDDC, 'Process')
}
