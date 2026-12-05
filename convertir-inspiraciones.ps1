# Convierte todos los PDF de .\inspiraciones a Markdown en .\inspiracion-markdown
# Uso: .\convertir-inspiraciones.ps1

$origen  = Join-Path $PSScriptRoot "inspiraciones"
$destino = Join-Path $PSScriptRoot "inspiracion-markdown"

if (-not (Test-Path $destino)) {
    New-Item -ItemType Directory -Path $destino | Out-Null
}

$pdfs = Get-ChildItem -Path $origen -Filter "*.pdf"

foreach ($pdf in $pdfs) {
    $nombreSalida = [System.IO.Path]::ChangeExtension($pdf.Name, "md")
    $rutaSalida = Join-Path $destino $nombreSalida

    Write-Host "Convirtiendo: $($pdf.Name)"
    py -m markitdown $pdf.FullName -o $rutaSalida

    if ($LASTEXITCODE -eq 0) {
        Write-Host "  OK -> $nombreSalida" -ForegroundColor Green
    } else {
        Write-Host "  ERROR al convertir $($pdf.Name)" -ForegroundColor Red
    }
}

Write-Host "`nListo. $($pdfs.Count) archivo(s) procesado(s)."
