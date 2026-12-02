[CmdletBinding()]
param(
    [string] $EngineRoot = 'C:/Program Files/Epic Games/UE_5.8',
    [string] $WorkDir,
    [ValidateSet('I01', 'I02', 'I03')][string] $Iteration = 'I01',
    [string] $M11Content,
    [ValidateSet('A', 'B', 'C')][string] $Composition = 'A'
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
if ($Iteration -eq 'I03' -and $hasEarth) {
    foreach ($name in 'L_MenuEarth.umap', 'BP_MenuEarth.uasset', 'T_MenuSky_MilkyWay.uasset') {
        if (!(Test-Path -LiteralPath "$destination/$name" -PathType Leaf)) {
            throw 'I03 expects a complete I02 scene. Set aside incomplete packages with Unreal closed.'
        }
    }
}

$version = Get-Content -Raw -LiteralPath (Join-Path $EngineRoot 'Engine/Build/Build.version') | ConvertFrom-Json
if (($version.MajorVersion, $version.MinorVersion, $version.PatchVersion -join '.') -ne '5.8.4') {
    throw 'Select Unreal Engine 5.8.4.'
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
if ($Iteration -in 'I02', 'I03' -and $hasEarth) {
    $previous = if ($Iteration -eq 'I03') { 'i02' } else { 'i01' }
    $backup = Join-Path $WorkDir "recovery-$previous"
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
$stagedMaterials = @()
if ($Iteration -eq 'I03') {
    $profile = Get-Content -Raw -LiteralPath "$PSScriptRoot/../ShipVisuals/EnterpriseD.json" | ConvertFrom-Json
    $source = Join-Path $repo 'assets/naves/starfleet/Gran Dama NCC1701-D/star_trek_online__uss_enterprise_d.glb'
    if ((Get-FileHash -LiteralPath $source).Hash -ne $profile.source_sha256) {
        throw 'The original Enterprise-D GLB does not match M09.'
    }
    $historicName = Split-Path -Leaf $profile.historical_package_root
    $shipDestination = Join-Path $projectDir "Content/$historicName"
    $presentation = Join-Path $projectDir 'Content/Ships/Galaxy/EnterpriseD'
    if (Test-Path -LiteralPath $shipDestination) {
        if (!(Test-Path -LiteralPath "$presentation/BP_EnterpriseD_Exterior.uasset" -PathType Leaf)) {
            throw 'An incomplete local Enterprise-D exists. Set aside the generated ship packages before retrying.'
        }
    } else {
        if (Test-Path -LiteralPath $presentation) {
            throw 'Presentation exists without its M11 geometry. Set aside the incomplete generated packages.'
        }
        if (!$M11Content) {
            $M11Content = Join-Path $repo ('TABULA RASA COPIA SEGURIDAD/08_VALHALLA_SEPARACION_PLATILLO_CUERPO/' +
                'RECURSOS_CON_ESTRUCTURA_ORIGINAL/Galaxy_M11_Test/Content')
        }
        $historic = Join-Path $M11Content $historicName
        $packages = $profile.m11_package_sha256.PSObject.Properties
        foreach ($package in $packages) {
            if ((Get-FileHash -LiteralPath (Join-Path $historic $package.Name)).Hash -ne $package.Value) {
                throw "M11 provenance check failed: $($package.Name)"
            }
        }
        foreach ($directory in 'StaticMeshes', 'Textures', 'Materials') {
            New-Item -ItemType Directory -Path "$shipDestination/$directory" -Force | Out-Null
        }
        foreach ($package in $packages) {
            $copy = Join-Path $shipDestination $package.Name
            Copy-Item -LiteralPath (Join-Path $historic $package.Name) -Destination $copy
            if ((Get-FileHash -LiteralPath $copy).Hash -ne $package.Value) {
                throw "M11 package copy differs: $($package.Name)"
            }
            if ($package.Name.StartsWith('Materials/')) {
                $stagedMaterials += $copy
            }
        }
    }
}
$oldWorkDir = $env:MENU_EARTH_WORK
$oldComposition = $env:MENU_EARTH_COMPOSITION
$oldTemp = $env:TEMP
$oldTmp = $env:TMP
$oldDDC = [Environment]::GetEnvironmentVariable('UE-LocalDataCachePath', 'Process')
try {
    $env:MENU_EARTH_WORK = $WorkDir
    $env:MENU_EARTH_COMPOSITION = $Composition
    $env:TEMP = "$WorkDir/tmp"
    $env:TMP = $env:TEMP
    [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath', "$WorkDir/ddc", 'Process')
    $editor = Join-Path $EngineRoot 'Engine/Binaries/Win64/UnrealEditor-Cmd.exe'
    $log = Join-Path $WorkDir 'build.log'
    $plugins = 'PythonScriptPlugin,EditorScriptingUtilities'
    switch ($Iteration) {
        I01 { $script = 'BuildMenuEarth.py'; $marker = 'MENU_EARTH_GENERATED' }
        I02 { $script = 'BuildMenuEarthI02.py'; $marker = 'MENU_EARTH_I02_GENERATED' }
        I03 {
            $script = 'BuildMenuEarthI03.py'
            $marker = 'MENU_EARTH_I03_GENERATED'
            $plugins += ',Interchange'
        }
    }
    & $editor $project -run=pythonscript "-Script=$PSScriptRoot/$script" `
        "-EnablePlugins=$plugins" -nullrhi `
        -unattended -nop4 -NoZenAutoLaunch -ddc=NoZenLocalFallback "-UserDir=$WorkDir/user" "-AbsLog=$log"
    $exitCode = $LASTEXITCODE
    $map = Join-Path $destination 'L_MenuEarth.umap'
    if ($exitCode -ne 0 -or !(Test-Path -LiteralPath $map) -or
        !(Select-String -Quiet -SimpleMatch -Pattern $marker -LiteralPath $log)) {
        throw "Unreal did not generate the map (exit code $exitCode). See $log"
    }
    if ($stagedMaterials.Count) {
        $unused = New-Item -ItemType Directory -Path "$WorkDir/m11-original-material-copies"
        foreach ($file in $stagedMaterials) {
            Move-Item -LiteralPath $file -Destination $unused.FullName
        }
    }
}
finally {
    $env:MENU_EARTH_WORK = $oldWorkDir
    $env:MENU_EARTH_COMPOSITION = $oldComposition
    $env:TEMP = $oldTemp
    $env:TMP = $oldTmp
    [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath', $oldDDC, 'Process')
}
