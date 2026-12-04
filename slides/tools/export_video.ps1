# Export a video (mp4) of slides first..last (with transitions: Morph, fade) using PowerPoint. Click animations are removed
# so each slide advances after $Seconds. Usage: powershell -File export_video.ps1 -Pptx <abs> -Mp4 <abs> -First 6 -Last 10 -Seconds 4
param([string]$Pptx, [string]$Mp4, [int]$First, [int]$Last, [int]$Seconds = 4)
$ErrorActionPreference = 'Stop'
$app = New-Object -ComObject PowerPoint.Application
try {
  $pres = $app.Presentations.Open($Pptx, $false, $false, $false)
  for ($i = $pres.Slides.Count; $i -ge 1; $i--) { if ($i -lt $First -or $i -gt $Last) { $pres.Slides.Item($i).Delete() } }
  foreach ($s in $pres.Slides) {
    $s.SlideShowTransition.AdvanceOnTime = -1
    $s.SlideShowTransition.AdvanceTime = $Seconds
    $seq = $s.TimeLine.MainSequence
    for ($k = $seq.Count; $k -ge 1; $k--) { $seq.Item($k).Delete() }
  }
  if (Test-Path $Mp4) { Remove-Item $Mp4 -Force }
  $pres.CreateVideo($Mp4, $true, $Seconds, 720, 30, 80)
  while ($pres.CreateVideoStatus -le 2) { Start-Sleep -Seconds 2 }
  Write-Host "status $($pres.CreateVideoStatus)"
  $pres.Close()
} finally { $app.Quit() }
