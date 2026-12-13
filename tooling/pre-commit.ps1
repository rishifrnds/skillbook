# State-system pre-commit hook (PowerShell variant).
# For Windows-native projects without Git Bash/WSL.
# Install:
#   Copy tooling/pre-commit.ps1 to <project>/.git/hooks/pre-commit.ps1
#   Create <project>/.git/hooks/pre-commit with contents:
#     #!/bin/sh
#     exec powershell.exe -ExecutionPolicy Bypass -File ".git/hooks/pre-commit.ps1"

$ErrorActionPreference = "Stop"

$msgFile = Join-Path (git rev-parse --git-dir) "COMMIT_EDITMSG"
$msg = if (Test-Path $msgFile) { Get-Content $msgFile -Raw } else { "" }

if ($msg -notmatch '^(wip|step|feat|fix|rotate):') { exit 0 }

$fail = $false

function Age-Minutes($path) {
    if (-not (Test-Path $path)) { return -1 }
    $mtime = (Get-Item $path).LastWriteTimeUtc
    return [int]((Get-Date).ToUniversalTime() - $mtime).TotalMinutes
}

$statusAge = Age-Minutes "STATUS.md"
if ($statusAge -lt 0) {
    Write-Host "[blocked] STATUS.md missing"; $fail = $true
}
elseif ($statusAge -gt 30) {
    Write-Host "[blocked] STATUS.md not updated in >30 minutes (age: ${statusAge}m)"; $fail = $true
}

if (-not (Test-Path "MEMORY.md")) {
    Write-Host "[blocked] MEMORY.md missing"; $fail = $true
}

if ((Test-Path "BLOCKERS.md") -and ((Get-Content "BLOCKERS.md" -Raw) -notmatch '^No active blockers')) {
    Write-Host "[warn] Active blockers present — make sure this commit doesn't conflict"
}

$staged = git diff --cached --name-only

if ($msg -match '^(wip|step):' -and ($staged -notmatch 'MEMORY\.md|STATUS\.md')) {
    Write-Host "[blocked] step commit must include MEMORY.md or STATUS.md updates"; $fail = $true
}

if ($msg -match '^rotate:') {
    if ($staged -notmatch '^archive/') {
        Write-Host "[blocked] rotate: commit must include archive/ additions"; $fail = $true
    }
    if ($staged -notmatch 'archive/INDEX\.md') {
        Write-Host "[blocked] rotate: commit must update archive/INDEX.md"; $fail = $true
    }
}

if (Test-Path ".session-lock") {
    $gi = if (Test-Path ".gitignore") { Get-Content ".gitignore" } else { @() }
    if ($gi -notcontains ".session-lock") {
        Write-Host "[blocked] .session-lock not in .gitignore"; $fail = $true
    }
    if ($staged -match '^\.session-lock$') {
        Write-Host "[blocked] .session-lock is staged for commit"; $fail = $true
    }
}

if ($fail) {
    Write-Host ""
    Write-Host "Commit blocked. Use --no-verify to override (log it in MEMORY.md as correction)."
    exit 1
}
exit 0
