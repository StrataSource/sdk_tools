#!/usr/bin/env pwsh

param(
    [parameter(mandatory)]
    [string] $MP4Dir
)

$WEBMRelDir = Join-Path -Path $pwd -ChildPath (Split-Path -Path $MP4Dir -Leaf)

if (!(Test-Path $WEBMRelDir -PathType Container)) {
    New-Item -ItemType Directory -Force -Path $WEBMRelDir | Out-Null
}

Get-ChildItem -Path $MP4Dir -Filter *.mp4 -File | ForEach-Object {

    $FileName = Join-Path -Path $WEBMRelDir -ChildPath ($_.BaseName + ".webm")

    ffmpeg -y -i $_.FullName -map 0:v -c:v libvpx-vp9 -crf 15 -b:v 0 -an $FileName

    if ($LASTEXITCODE -ne 0) {
        Write-Warning "Failed to convert: $($_.Name)"
    }
    else {
        Write-Host "Converted: $($_.Name)"
    }
}
