$path = Join-Path $PSScriptRoot 'README.md'
$s = [IO.File]::ReadAllText($path)
$s = $s.Replace('assets/data-lab.svg','assets/data-lab.png').Replace('assets/loss-landscape.svg','assets/loss-landscape.png').Replace('Synthetic clusters and correlation heatmap','Synthetic 3D clusters and correlation matrix')
if ($s -notmatch 'assets/gradient-descent.gif') {
  $s = $s -replace '(<img src="assets/loss-landscape.png"[^>]*>)', ('$1' + "`r`n" + '<img src="assets/gradient-descent.gif" width="100%" alt="Illustrative gradient descent animation" />')
}
[IO.File]::WriteAllText($path,$s,(New-Object System.Text.UTF8Encoding($false)))
