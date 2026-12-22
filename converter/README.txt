convert_bik_to_webm.ps1 - A Windows PowerShell script to mass convert BIK files to WEBM.

Takes one argument, the full path to the folder with the BIKs you wish to convert.
This means you can drag the folder over the script in File Explorer and it will convert the
videos in that folder. It will place the converted WEBM files in a folder of the same name
next to this script.

This script optimizes quality over file size, but you should still see substantial
reductions in file size compared to BIK videos.

Requires the latest version of ffmpeg installed and placed on the PATH. If you don't know
what that means, download ffmpeg from https://www.gyan.dev/ffmpeg/builds/ffmpeg-git-full.7z
Extract this file, and copy <extracted folder>/bin/ffmpeg.exe to the same folder as this script.

ONLY VERSION 1 BIKS CAN BE CONVERTED BY FFMPEG! If you need to convert a version 2 BIK, use the RAD Video Tools to convert the BIK back to a version 1 BIK before conversion.

create_background_video.ps1 - A Windows PowerShell script to mass convert MP4 files to WEBM for the P2:CE background videos.

Based on the convert_bik_to_webm.ps1 so works about the same but this will strip the audio channel out of the video and focus on outputting high quality videos.
