<#
.SYNOPSIS
PowerShell runner for standalone skill repository hpe-cosmetic-claim-substantiation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hpe-cosmetic-claim-substantiation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '373'
$SkillSlug = 'hpe-cosmetic-claim-substantiation'
$RepoUrl = 'https://github.com/vbc-official/hpe-cosmetic-claim-substantiation.git'

$RequiredInputs = @(
    @{ Field = 'Danh sách Claims dự kiến'; Detail = 'Toàn bộ câu chữ tuyên bố công dụng định in trên bao bì, website, video quảng cáo (ví dụ: ''dưỡng ẩm 24h'', ''giảm mụn sau 7 ngày'').' },
    @{ Field = 'Công thức & Tài liệu từ nhà máy'; Detail = 'Bảng thành phần INCI, nồng độ hoạt chất và dữ liệu thử nghiệm từ nhà cung cấp nguyên liệu hoặc nhà máy gia công.' },
    @{ Field = 'Kết quả thử nghiệm thành phẩm'; Detail = 'Các báo cáo test lâm sàng (Clinical test), test kích ứng (Patch test), test chỉ số chống nắng (SPF/PA) hoặc khảo sát người dùng (nếu có).' },
    @{ Field = 'Nhóm đối tượng khách hàng'; Detail = 'Sản phẩm dành cho da thường, da nhạy cảm, phụ nữ mang thai hay trẻ em (yêu cầu mức độ bằng chứng an toàn cao hơn).' }
)
$Checklist = @(
    'Bảng Ma trận thẩm định Claims (Claim Substantiation Matrix) đối chiếu từng câu chữ với bằng chứng tương ứng.',
    'Danh mục loại hình thử nghiệm cần đặt hàng phòng Lab (SPF, Patch test, Corneometer, Consumer test) cho từng dòng sản phẩm.',
    'Bộ quy chuẩn viết chú thích (Disclaimer) hợp lệ cho bao bì và nội dung quảng cáo.',
    'Hồ sơ bằng chứng công dụng hoàn chỉnh sẵn sàng lưu trữ trong Phần 4 của PIF.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm chứng bằng chứng khoa học cho tuyên bố công dụng mỹ phẩm (Claims)'
            Category = 'Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
