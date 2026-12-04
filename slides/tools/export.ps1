# Export every slide to PNG (1920x1080) and a PDF using PowerPoint (COM). Usage:
#   powershell -NoProfile -File slides/tools/export.ps1 -Pptx <abs pptx> -PngDir <abs dir> -Pdf <abs pdf>
param([string]$Pptx, [string]$PngDir, [string]$Pdf)
$ErrorActionPreference = 'Stop'
$app = New-Object -ComObject PowerPoint.Application
try {
  $pres = $app.Presentations.Open($Pptx, $true, $false, $false)
  New-Item -ItemType Directory -Force $PngDir | Out-Null
  Get-ChildItem $PngDir -Filter *.png | Remove-Item -Force
  foreach ($s in $pres.Slides) {
    $n = '{0:D2}' -f $s.SlideIndex
    $s.Export((Join-Path $PngDir "slide-$n.png"), 'PNG', 1920, 1080)
  }
  if ($Pdf) { $pres.SaveAs($Pdf, 32) }
  $pres.Close()
} finally { $app.Quit() }
Write-Host "exported"
