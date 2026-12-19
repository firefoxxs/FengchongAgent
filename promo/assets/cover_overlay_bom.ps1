# -*- coding: utf-8 -*-
# 封面叠加层：标题 + 终端风格面板 + 底部署名（透明背景，供 gimp 合成）
Add-Type -AssemblyName System.Drawing
$bmp = New-Object System.Drawing.Bitmap(1280, 720)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAlias

$brushWhite = [System.Drawing.Brushes]::White
$accent  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255,127,208,255))
$green   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255,120,230,120))

# 主标题
$f1 = New-Object System.Drawing.Font('Microsoft YaHei', 56, [System.Drawing.FontStyle]::Bold)
$g.DrawString('实测：让AI自主管理开源仓库', $f1, $brushWhite, 80, 80)

# 副标题
$f2 = New-Object System.Drawing.Font('Microsoft YaHei', 32, [System.Drawing.FontStyle]::Bold)
$g.DrawString('自改文档 · 自抓Bug · 发文章 · 推代码', $f2, $accent, 84, 200)

# 终端面板
$panel = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(210,8,18,28))
$g.FillRectangle($panel, 80, 300, 720, 310)
$pen = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(255,127,208,255)), 3
$g.DrawRectangle($pen, 80, 300, 720, 310)

$f3 = New-Object System.Drawing.Font('Consolas', 24, [System.Drawing.FontStyle]::Bold)
$g.DrawString('fengchong@repo:~$ git push origin master', $f3, $green, 110, 330)
$g.DrawString('[OK] 3 commits | 2 remotes in sync',      $f3, $green, 110, 385)
$g.DrawString('fengchong@repo:~$ fix-typo promom->promo', $f3, $green, 110, 440)
$g.DrawString('[OK] self-healed commit 8fb3eb8',          $f3, $green, 110, 495)
$g.DrawString('fengchong@repo:~$ publish --cover=gimp',   $f3, $green, 110, 550)

# 底部署名
$f4 = New-Object System.Drawing.Font('Microsoft YaHei', 24, [System.Drawing.FontStyle]::Bold)
$g.DrawString('Fengchong Agent · 完全开源 MIT', $f4, $brushWhite, 850, 630)

$bmp.Save('overlay.png', [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
Write-Output 'overlay.png done'

