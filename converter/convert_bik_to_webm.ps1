#!/usr/bin/env pwsh

param(
    [parameter(mandatory)]
    [string] $BIKDir
)

$WEBMRelDir = Join-Path -Path $pwd -ChildPath (Split-Path -Path $BIKDir -Leaf)

if (!(Test-Path $WEBMRelDir -PathType Container)) {
    New-Item -ItemType Directory -Force -Path $WEBMRelDir | Out-Null
}

Get-ChildItem -Path $BIKDir -Filter *.bik -File | ForEach-Object {

    $FileName = Join-Path -Path $WEBMRelDir -ChildPath ($_.BaseName + ".webm")

    ffmpeg -y -i $_.FullName -map 0:v -c:v libvpx-vp9 -crf 16 -b:v 8M -map 0:v -c:a libvorbis -map 0:a? $FileName

    if ($LASTEXITCODE -ne 0) {
        Write-Warning "Failed to convert: $($_.Name)"
    }
    else {
        Write-Host "Converted: $($_.Name)"
    }
}
