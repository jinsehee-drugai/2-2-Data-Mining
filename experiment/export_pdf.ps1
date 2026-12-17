# Convert a .docx to .pdf with Microsoft Word, print the page count, and show how full each page is.
# Usage (Git Bash or PowerShell, use forward slashes):
#   powershell -NoProfile -ExecutionPolicy Bypass -File experiment/export_pdf.ps1 -src report/report.docx -pdf report/report.pdf
# Output lines:
#   pages=N
#   page 3 land=0 fill=42% captions=[Figure 4@0.11]
#   WARN ...      (pages under 70 % full, captions stranded at the bottom of a page)
param([Parameter(Mandatory=$true)][string]$src, [Parameter(Mandatory=$true)][string]$pdf)
$src = (Resolve-Path $src).Path
$pdfFull = [System.IO.Path]::GetFullPath((Join-Path (Get-Location).Path $pdf))
try { $w = New-Object -ComObject Word.Application } catch {
  "NO_WORD: Microsoft Word is not installed. Do not look for another way to make the pdf: keep report/report.docx, write in run_report.md that the pdf was not made and the page count was not checked, then run finish_stage.py 3."
  exit 3
}
$w.Visible = $false
try {
  try { $d = $w.Documents.Open($src, $false, $true) } catch {
    "WORD_CANNOT_OPEN: Word says the .docx is damaged. Most common cause: an equation was rebuilt by hand. Put the whole content of report/assets/equations/eqN.xml (one <m:oMathPara> element) into the paragraph unchanged. Run experiment/check_docx.py: its equation line shows what is wrong."
    $w.Quit()
    exit 2
  }
  $d.Repaginate()
  $n = $d.ComputeStatistics(2)
  $d.ExportAsFixedFormat($pdfFull, 17)
  "pages=$n"
  $bottom = @{}; $height = @{}; $land = @{}; $capList = New-Object System.Collections.ArrayList
  foreach ($p in $d.Paragraphs) {
    $r = $p.Range
    $e = $r.End - 1
    if ($e -lt $r.Start) { $e = $r.Start }
    $rr = $d.Range($e, $e)
    $pg = [int]$rr.Information(3)
    $y = [double]$rr.Information(6)
    $h = 14
    if ($r.InlineShapes.Count -gt 0) {
      $h = 0
      foreach ($s in $r.InlineShapes) { if ($s.Height -gt $h) { $h = $s.Height } }
    }
    if (-not $bottom.ContainsKey($pg)) { $bottom[$pg] = 0 }
    $b = $y + $h
    if ($b -gt $bottom[$pg]) { $bottom[$pg] = $b }
    $ph = [double]$rr.PageSetup.PageHeight
    $height[$pg] = $ph
    $land[$pg] = [int]($rr.PageSetup.Orientation)
    $t = $r.Text
    if ($t.Length -gt 12 -and $t -match ('^\s*(Figure|Table)\s+(\d+)\s*[' + [char]0x2014 + [char]0x2013 + '-]')) {
      [void]$capList.Add(("{0}|{1} {2}@{3:N2}" -f $pg, $Matches[1], $Matches[2], ($y / $ph)))
    }
  }
  $warn = 0
  for ($i = 1; $i -le $n; $i++) {
    if (-not $bottom.ContainsKey($i)) { "page $i (empty)"; continue }
    $fill = $bottom[$i] / $height[$i]
    $cs = (($capList | Where-Object { $_.StartsWith("$i|") } | ForEach-Object { $_.Substring($_.IndexOf('|') + 1) }) -join ', ')
    "page {0} land={1} fill={2:N0}% captions=[{3}]" -f $i, $land[$i], ($fill * 100), $cs
  }
  foreach ($c in $capList) {
    $parts = $c.Split('|'); $pgc = [int]$parts[0]; $yy = [double]($parts[1].Split('@')[1])
    if ($yy -gt 0.88) { "   WARN caption '{0}' is at the very bottom of page {1} (its figure or table is probably on the next page)" -f $parts[1], $pgc; $warn++ }
  }
  $seen = @{}
  foreach ($c in $capList) {
    $k = $c.Split('|')[1].Split('@')[0]
    if ($seen.ContainsKey($k)) { "   WARN caption '$k' appears twice" ; $warn++ } else { $seen[$k] = 1 }
  }
  "warnings=$warn"
  $d.Close($false)
} finally { $w.Quit() }
