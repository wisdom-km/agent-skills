# 抢答小测验：每句人话只能有一个 Skill 站起来。
# 只核对 routing.json 里列出的 SKILL.md 的 description。不启动 agent，也不证明真实会话会选对。
param(
  [string]$SkillsRoot = "",
  [string]$CasesPath = ""
)

$ErrorActionPreference = "Stop"
if (-not $CasesPath) {
  $beside = Join-Path $PSScriptRoot "routing.json"
  $inRepo = Join-Path $PSScriptRoot "..\evals\routing.json"
  if (Test-Path -LiteralPath $beside) { $CasesPath = $beside }
  elseif (Test-Path -LiteralPath $inRepo) { $CasesPath = $inRepo }
  else { throw "找不到 routing.json。用 -CasesPath 指向它。" }
}
if (-not $SkillsRoot) {
  $siblingSkills = Join-Path $PSScriptRoot "..\skills"
  if (Test-Path -LiteralPath $siblingSkills) { $SkillsRoot = $siblingSkills }
  else { throw "找不到 skills 目录。用 -SkillsRoot 指向它。" }
}

$spec = Get-Content -LiteralPath $CasesPath -Raw -Encoding utf8 | ConvertFrom-Json
$descriptions = @{}
foreach ($name in $spec.skills) {
  $path = Join-Path $SkillsRoot "$name\SKILL.md"
  if (-not (Test-Path -LiteralPath $path)) { throw "缺少 $path" }
  $raw = Get-Content -LiteralPath $path -Raw -Encoding utf8
  if ($raw -notmatch '(?s)^---\r?\n.*?\r?\n---') { throw "$name 没有 frontmatter" }
  $descriptions[$name] = $Matches[0]
}

$failed = 0
foreach ($case in $spec.cases) {
  $stood = @()
  foreach ($name in $spec.skills) {
    if ($descriptions[$name].Contains($case.anchor)) { $stood += $name }
  }
  $ok = ($stood.Count -eq 1) -and ($stood[0] -eq $case.skill)
  if ($ok) {
    Write-Host "PASS  $($case.skill)  $($case.sentence)"
  } else {
    $failed++
    $who = if ($stood.Count -eq 0) { "没有人" } else { $stood -join ", " }
    Write-Host "FAIL  $($case.sentence)"
    Write-Host "      锚点: $($case.anchor)"
    Write-Host "      站起来: $who"
    Write-Host "      应该是: $($case.skill)"
  }
}

if ($failed -gt 0) {
  Write-Host "未通过: $failed / $($spec.cases.Count)。两个人同时站起来，或没有人站起来，都算失败。"
  exit 1
}
Write-Host "通过: $($spec.cases.Count) 句，每句正好一个 Skill。这不是真实会话测验。"
exit 0
