#requires -Version 7.3
[CmdletBinding()]
param(
    [switch]$Apply,
    [switch]$LocalReviewComplete,
    [string[]]$AdditionalCheckout = @(),
    [hashtable]$KeepBranch = @{},
    [string]$LogPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
# Capture the exit code ourselves, including the documented negative Git results.
$PSNativeCommandUseErrorActionPreference = $false

$repository = 'robdor80/Videojuego_StarTrek'
$api = "repos/$repository"
$manifest = 'proyecto/docs/architecture/host/SANEAMIENTO_HOST_MANIFIESTO.md'
$source = 'https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7867244975'
$auditBase = 'd1171225616d688317511b26cbc031c659e730df'
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path

function Invoke-Checked {
    param([string]$Executable, [string[]]$Arguments, [int[]]$Allowed = @(0))
    $output = @(& $Executable @Arguments 2>&1)
    if ($LASTEXITCODE -notin $Allowed) {
        # A Git transport error may contain a private path or credential-bearing URL.
        throw "$Executable $($Arguments[0]) devolvio codigo $LASTEXITCODE"
    }
    @{ Code = $LASTEXITCODE; Output = @($output | ForEach-Object { $_.ToString() }) }
}

function Invoke-Git {
    param([string]$Checkout, [string[]]$Arguments, [int[]]$Allowed = @(0))
    Invoke-Checked 'git' (@('-C', $Checkout) + $Arguments) $Allowed
}

function Get-GitHubJson {
    param([string]$Endpoint)
    $json = (Invoke-Checked 'gh' @('api', '--hostname', 'github.com', '-H',
        'X-GitHub-Api-Version: 2022-11-28', $Endpoint)).Output -join "`n"
    ConvertFrom-Json -InputObject $json -AsHashtable -NoEnumerate
}

function Assert-Repository {
    param([string]$Checkout)
    $gitRoot = (Invoke-Git $Checkout @('rev-parse', '--show-toplevel')).Output
    if ($gitRoot.Count -ne 1 -or (Resolve-Path -LiteralPath $gitRoot[0]).Path -ne $Checkout) {
        throw 'La ruta debe ser la raiz de un checkout del repositorio'
    }
    foreach ($direction in @(@('--all'), @('--push', '--all'))) {
        $urls = (Invoke-Git $Checkout (@('remote', 'get-url') + $direction + 'origin')).Output
        if ($urls.Count -ne 1 -or $urls[0] -cnotmatch '^(https://github[.]com/|git@github[.]com:|ssh://git@github[.]com/)robdor80/Videojuego_StarTrek([.]git)?$') {
            throw 'origin debe identificar exclusivamente el repositorio autorizado para lectura y escritura'
        }
    }
}

function Get-RemoteHeads {
    param([string[]]$Names = @())
    $refs = [System.Collections.Generic.Dictionary[string,string]]::new([StringComparer]::Ordinal)
    $result = Invoke-Git $root (@('ls-remote', '--refs', '--heads', 'origin') + $Names)
    foreach ($line in $result.Output) {
        if ($line -cnotmatch '^(?<sha>[0-9a-f]{40})\trefs/heads/(?<name>.+)$') {
            throw 'Respuesta de referencias remotas inesperada'
        }
        $refs.Add($Matches.name, $Matches.sha)
    }
    return ,$refs
}

function Test-RemoteDependencies {
    param($Row)
    $escaped = [uri]::EscapeDataString($Row.Branch)
    $branch = Get-GitHubJson "$api/branches/$escaped"
    if ($branch.name -cne $Row.Branch -or $branch.commit.sha -cne $Row.Expected) {
        throw 'GitHub devuelve nombre o SHA distinto del auditado'
    }
    if ($branch.protected -isnot [bool] -or $branch.protection.enabled -isnot [bool]) {
        throw 'Proteccion clasica no verificable'
    }
    if ($branch.protected -or $branch.protection.enabled) {
        throw 'Rama protegida segun GitHub'
    }
    $rules = Get-GitHubJson "$api/rules/branches/$escaped"
    if ($rules -isnot [array] -or $rules.Count -ne 0) {
        throw 'Reglas efectivas presentes o no verificables'
    }

    $pages = (Invoke-Checked 'gh' @('api', '--hostname', 'github.com', '-H',
        'X-GitHub-Api-Version: 2022-11-28', '--paginate', '--jq', '{pulls: .} | @json',
        "$api/pulls?state=open&per_page=100")).Output
    if (!$pages.Count) { throw 'Inventario de PR abiertas no verificable' }
    foreach ($page in $pages) {
        $pulls = (ConvertFrom-Json -InputObject $page -AsHashtable).pulls
        if ($pulls -isnot [array]) { throw 'Pagina de PR abiertas no verificable' }
        foreach ($pr in $pulls) {
            if (!$pr.head.ref -or !$pr.base.ref -or $pr.base.repo.full_name -cne $repository) {
                throw 'Origen o destino de PR abierta no verificable'
            }
            if ($pr.base.ref -ceq $Row.Branch -or
                ($pr.head.ref -ceq $Row.Branch -and (!$pr.head.repo -or $pr.head.repo.full_name -ceq $repository))) {
                throw "Dependencia de PR abierta #$($pr.number)"
            }
        }
    }
}

function Assert-NoReference {
    param([string]$Checkout, [string]$Branch, [string[]]$Search)
    # Exclude only the published allowlist. Other tracked and untracked texts
    # (including scripts and CI) can be dependencies regardless of extension.
    $arguments = @('grep', '-I', '-q', '-F', '-e', $Branch) + $Search
    $result = Invoke-Git $Checkout ($arguments + @('--', '.', ":(top,exclude,literal)$manifest")) @(0, 1)
    if ($result.Code -eq 0) { throw 'Referencia literal en documentacion o configuracion del repositorio' }
}

function Test-LocalDependencies {
    param([string]$Branch, [string]$Expected, [string[]]$Checkouts)
    foreach ($checkout in $Checkouts) {
        Assert-Repository $checkout
        $isShallow = (Invoke-Git $checkout @('rev-parse', '--is-shallow-repository')).Output
        if ($isShallow.Count -ne 1 -or $isShallow[0] -cne 'false') { throw 'Checkout local superficial o no verificable' }

        $locals = (Invoke-Git $checkout @('for-each-ref', '--format=%(refname)%09%(upstream)', 'refs/heads')).Output
        foreach ($local in $locals) {
            $name, $upstream = $local -csplit "`t", 2
            if ($name -ieq "refs/heads/$Branch" -or $upstream -ieq "refs/remotes/origin/$Branch") {
                throw 'Rama local o upstream dependiente'
            }
            Assert-NoReference $checkout $Branch @($name)
        }

        $porcelain = (Invoke-Git $checkout @('worktree', 'list', '--porcelain', '-z')).Output -join "`n"
        $atCandidate = $false
        foreach ($field in ($porcelain -split "`0")) {
            if ($field.StartsWith('worktree ')) {
                $worktree = $field.Substring(9)
                if (!(Test-Path -LiteralPath $worktree -PathType Container)) { throw 'Worktree local no accesible' }
                Assert-NoReference $worktree $Branch @('--untracked')
                Assert-NoReference $worktree $Branch @('--cached')
                Assert-NoReference $worktree $Branch @('HEAD')
                $config = (Invoke-Git $worktree @('config', '--get-regexp', '^(branch\..*\.merge|remote\..*\.(fetch|push))$') @(0, 1)).Output
                if ($config | Select-String -Quiet -SimpleMatch $Branch) {
                    throw 'Upstream o refspec de push dependiente'
                }
            } elseif ($field -ceq "HEAD $Expected") {
                $atCandidate = $true
            } elseif ($field -ceq 'detached' -and $atCandidate) {
                throw 'Worktree desligado en el SHA de la candidata'
            } elseif ($field -eq '') {
                $atCandidate = $false
            } elseif ($field.StartsWith('prunable') -or $field -ceq 'bare') {
                throw 'Worktree imposible de revisar'
            }
        }
        if (!$porcelain.StartsWith('worktree ') -or !$porcelain.EndsWith("`0`0")) {
            throw 'Inventario de worktrees no verificable'
        }
    }
}

$manifestText = [IO.File]::ReadAllText((Join-Path $root $manifest)).Replace("`r`n", "`n").TrimEnd("`n")
$digest = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($manifestText)))
if ($digest -cne 'EE8F0D6BBCE0095B2EF5ABE29FD05923D3D34AE408A0B62FF4D232C7D9EBCB64') {
    throw 'El manifiesto debe coincidir con el comentario vinculante de #332'
}
$table = [regex]::Matches($manifestText, '(?m)^(?<branch>[a-zA-Z0-9][a-zA-Z0-9/._-]+) \| (?<sha>[0-9a-f]{40})$')
if ($table.Count -ne 80) { throw 'Se esperaban 21 candidatas y 59 ramas a conservar' }
$rows = @($table | Select-Object -First 21 | ForEach-Object {
    [pscustomobject]@{
        Branch = $_.Groups['branch'].Value
        Expected = $_.Groups['sha'].Value
        Before = $null
        After = $null
        Decision = 'PENDIENTE'
        Reason = $null
    }
})

if (!$LogPath) {
    $timestamp = [DateTime]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')
    $LogPath = Join-Path $root "laboratorios/saneamiento-host/limpieza-$timestamp.json"
}
$LogPath = [IO.Path]::GetFullPath($LogPath)
$started = [DateTime]::UtcNow
$report = [ordered]@{
    Repository = $repository
    Manifest = $source
    AuditBase = $auditBase
    CheckedMain = $null
    FinalMain = $null
    Mode = if ($Apply) { 'APLICACION' } else { 'SIMULACION' }
    LocalReviewComplete = [bool]$LocalReviewComplete
    StartedUtc = $started.ToString('o')
    UpdatedUtc = $null
    Error = $null
    OutOfScopeRefChanges = @()
    Branches = $rows
}

$directory = Split-Path -Parent $LogPath
New-Item -ItemType Directory -Path $directory -Force | Out-Null
# Reserve a unique file before any push. Keep each decision even if a later branch fails.
$log = [IO.File]::Open($LogPath, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::Read)
$log.Close()
function Save-Report {
    $report.UpdatedUtc = [DateTime]::UtcNow.ToString('o')
    $temporary = "$LogPath.$([Guid]::NewGuid().ToString('N')).tmp"
    try {
        [IO.File]::WriteAllText($temporary, ($report | ConvertTo-Json -Depth 7))
        [IO.File]::Move($temporary, $LogPath, $true)
    } finally {
        [IO.File]::Delete($temporary)
    }
}
Save-Report

$before = $null
try {
    if ($Apply -and (!$IsWindows -or !$LocalReviewComplete)) {
        throw 'La aplicacion requiere Windows y confirmacion explicita de la revision de dependencias locales y externas'
    }
    foreach ($branch in $KeepBranch.Keys) {
        if ($branch -cnotin $rows.Branch -or [string]::IsNullOrWhiteSpace($KeepBranch[$branch])) {
            throw 'KeepBranch requiere una candidata del manifiesto y un motivo de conservacion'
        }
    }
    $checkouts = @($root) + @($AdditionalCheckout | ForEach-Object { (Resolve-Path -LiteralPath $_).Path })
    Assert-Repository $root
    $repo = Get-GitHubJson $api
    if ($repo.id -ne 1402202034 -or $repo.full_name -cne $repository -or
        $repo.default_branch -cne 'main' -or ($Apply -and $repo.permissions.admin -ne $true)) {
        throw 'Identidad, rama por defecto o acceso administrativo de GitHub no verificados'
    }

    $before = Get-RemoteHeads
    $main = $before['main']
    $report.CheckedMain = $main
    if (!$main) { throw 'main remoto ausente' }
    foreach ($row in $rows) {
        if ($before.ContainsKey($row.Branch)) { $row.Before = $before[$row.Branch] }
    }

    Invoke-Git $root @('fetch', '--no-tags', '--no-prune', '--no-recurse-submodules', 'origin',
                      '+refs/heads/*:refs/remotes/origin/*') | Out-Null
    $ref = (Invoke-Git $root @('rev-parse', '--verify', 'refs/remotes/origin/main')).Output
    if ($ref.Count -ne 1 -or $ref[0] -cne $main) { throw 'main cambio durante la actualizacion de referencias' }
    if ((Invoke-Git $root @('merge-base', '--is-ancestor', $auditBase, $main) @(0, 1)).Code -ne 0) {
        throw 'El corte auditado no es ancestro del main actual'
    }

    foreach ($row in $rows) {
        try {
            if (!$row.Before) { throw 'Referencia ausente al iniciar; borrado no atribuible a esta ejecucion' }
            if ($KeepBranch.ContainsKey($row.Branch)) {
                throw "Conservacion indicada por el propietario: $($KeepBranch[$row.Branch])"
            }
            if ($row.Before -cne $row.Expected) { throw 'SHA remoto distinto del auditado' }
            $tracking = "refs/remotes/origin/$($row.Branch)"
            $trackingSha = (Invoke-Git $root @('rev-parse', '--verify', $tracking)).Output
            if ($trackingSha.Count -ne 1 -or $trackingSha[0] -cne $row.Expected) {
                throw 'SHA actualizado distinto del auditado'
            }
            $exclusive = (Invoke-Git $root @('rev-list', '--count', "$main..$($row.Expected)")).Output
            if ((Invoke-Git $root @('merge-base', '--is-ancestor', $row.Expected, $main) @(0, 1)).Code -ne 0 -or
                $exclusive.Count -ne 1 -or $exclusive[0] -cne '0') {
                throw 'Hay commits exclusivos o falta ascendencia respecto de main'
            }

            Assert-NoReference $root $row.Branch @($main)
            Test-LocalDependencies $row.Branch $row.Expected $checkouts
            Test-RemoteDependencies $row
            $fullRef = "refs/heads/$($row.Branch)"
            $latest = Get-RemoteHeads @('refs/heads/main', $fullRef)
            if (!$latest.ContainsKey('main') -or $latest['main'] -cne $main -or
                !$latest.ContainsKey($row.Branch) -or $latest[$row.Branch] -cne $row.Expected) {
                throw 'main o la candidata cambio durante la comprobacion'
            }

            if (!$Apply) {
                $row.Decision = 'SIMULADA'
                $row.Reason = 'Comprobaciones visibles conformes; aplicacion sujeta a revision local y externa'
                continue
            }
            # The exact destination and expected old SHA are checked by Git
            # during the update. A concurrently advanced ref fails the lease.
            $row.Decision = 'BORRADO_POR_VERIFICAR'
            Save-Report
            Invoke-Git $root @('-c', 'remote.origin.mirror=false', 'push', '--no-follow-tags',
                '--recurse-submodules=no', "--force-with-lease=${fullRef}:$($row.Expected)", 'origin', ":${fullRef}") | Out-Null
            if ((Get-RemoteHeads @($fullRef)).ContainsKey($row.Branch)) {
                throw 'La referencia sigue presente despues del push'
            }
            $row.Decision = 'ELIMINADA'
            $row.Reason = 'Push con lease exacto confirmado mediante ls-remote'
        } catch {
            if ($row.Decision -eq 'BORRADO_POR_VERIFICAR' -or !$row.Before) { $row.Decision = 'EXCEPCION' }
            else { $row.Decision = 'CONSERVADA' }
            $row.Reason = $_.Exception.Message
        } finally {
            Save-Report
        }
    }
} catch {
    $report.Error = $_.Exception.Message
    foreach ($row in $rows | Where-Object Decision -eq 'PENDIENTE') {
        $row.Decision = 'EXCEPCION'
        $row.Reason = $report.Error
    }
} finally {
    if ($null -ne $before) {
        try {
            $after = Get-RemoteHeads
            $report.FinalMain = $after['main']
            foreach ($row in $rows) {
                if ($after.ContainsKey($row.Branch)) { $row.After = $after[$row.Branch] }
                if (($row.Decision -eq 'ELIMINADA' -and $row.After) -or
                    ($row.Decision -in @('CONSERVADA', 'SIMULADA') -and $row.Before -cne $row.After)) {
                    $row.Decision = 'EXCEPCION'
                    $row.Reason += '; referencia distinta al verificar el cierre'
                }
            }
            $candidates = @($rows.Branch)
            $report.OutOfScopeRefChanges = @((@($before.Keys) + @($after.Keys) | Sort-Object -Unique -CaseSensitive) |
                Where-Object { $_ -cnotin $candidates -and $before[$_] -cne $after[$_] })
        } catch {
            $report.Error = "Verificacion remota final fallida: $($_.Exception.Message)"
        }
    }
    Save-Report
}
Write-Output "Registro de limpieza: $LogPath"
$rows | Format-Table Branch, Decision, Reason -AutoSize
if ($report.Error -or @($rows | Where-Object Decision -eq 'EXCEPCION').Count -or $report.OutOfScopeRefChanges.Count) {
    exit 1
}
