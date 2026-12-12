# Push the complete Sales Performance Dashboard folder to the HCL GitHub repository.
# Run this script from the extracted project root in PowerShell on Windows.
$ErrorActionPreference = "Stop"
$RepoUrl = "https://github.com/nkshhh11/sales-performance-dashboard.git"
$ProjectRoot = $PSScriptRoot
$Parent = Split-Path $ProjectRoot -Parent
$ClonePath = Join-Path $Parent "sales-performance-dashboard-git"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "Git is not installed or not on PATH. Install Git for Windows and retry."
}
if (Test-Path (Join-Path $ClonePath ".git")) {
    Write-Host "Using existing clone at $ClonePath" -ForegroundColor Cyan
} elseif (Test-Path $ClonePath) {
    throw "Target folder exists but is not a Git clone: $ClonePath"
} else {
    git clone $RepoUrl $ClonePath
    if ($LASTEXITCODE -ne 0) { throw "git clone failed. Check network/authentication." }
}

$ExcludedDirs = @(".git", ".venv", "venv", "env", "__pycache__", ".pytest_cache", ".ipynb_checkpoints")
$RoboArgs = @($ProjectRoot, $ClonePath, "/E", "/XD") + $ExcludedDirs + @("/XF", "*.pyc", "*.db-journal", "*.sqlite-journal", "/R:2", "/W:2", "/NFL", "/NDL", "/NP")
robocopy @RoboArgs | Out-Host
if ($LASTEXITCODE -ge 8) { throw "File copy failed (robocopy exit code $LASTEXITCODE)." }

Set-Location $ClonePath
git add -A
if ($LASTEXITCODE -ne 0) { throw "git add failed." }
git diff --cached --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "No new changes to commit. Repository is up to date." -ForegroundColor Green
    exit 0
}
git status --short
git commit -m "Add complete Sales Performance Dashboard and HCL submission artefacts"
if ($LASTEXITCODE -ne 0) { throw "git commit failed. Configure git user.name and git user.email." }
git push origin main
if ($LASTEXITCODE -ne 0) { throw "git push failed. Complete GitHub sign-in and retry." }
Write-Host "Project pushed: https://github.com/nkshhh11/sales-performance-dashboard" -ForegroundColor Green
