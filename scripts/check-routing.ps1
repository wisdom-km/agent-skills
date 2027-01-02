# Static routing check: each anchor must appear in exactly one skill description.
# Does not start an agent. scripts/validate.py performs the same check in CI.
param([string]$SkillsRoot = "", [string]$CasesPath = "")
$ErrorActionPreference = "Stop"
if (-not $CasesPath) { $CasesPath = Join-Path $PSScriptRoot "..\evals\routing.json" }
if (-not $SkillsRoot) { $SkillsRoot = Join-Path $PSScriptRoot "..\skills" }
$spec = Get-Content -LiteralPath $CasesPath -Raw -Encoding utf8 | ConvertFrom-Json
$heads = @{}
foreach ($name in $spec.skills) {
  $raw = Get-Content -LiteralPath (Join-Path $SkillsRoot "$name\SKILL.md") -Raw -Encoding utf8
  if ($raw -notmatch '(?s)^---\r?\n.*?\r?\n---') { throw "$name has no frontmatter" }
  $heads[$name] = $Matches[0]
}
$failed = 0
foreach ($case in $spec.cases) {
  $hit = @($spec.skills | Where-Object { $heads[$_].Contains($case.anchor) })
  if ($hit.Count -eq 1 -and $hit[0] -eq $case.skill) { Write-Host "PASS  $($case.skill)" }
  else { $failed++; Write-Host "FAIL  '$($case.anchor)' expected $($case.skill), matched: $($hit -join ', ')" }
}
if ($failed) { exit 1 }
Write-Host "All $($spec.cases.Count) anchors unique."
