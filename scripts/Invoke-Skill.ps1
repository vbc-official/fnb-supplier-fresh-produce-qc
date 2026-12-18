<#
.SYNOPSIS
PowerShell runner for standalone skill repository fnb-supplier-fresh-produce-qc.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fnb-supplier-fresh-produce-qc'
)

$ErrorActionPreference = 'Stop'
$SkillId = '321'
$SkillSlug = 'fnb-supplier-fresh-produce-qc'
$RepoUrl = 'https://github.com/vbc-official/fnb-supplier-fresh-produce-qc.git'

$RequiredInputs = @(
    @{ Field = 'Danh mục nguyên liệu tươi sống'; Detail = 'Các nhóm hàng nhập hằng ngày: thịt gia súc/gia cầm, thủy hải sản, rau củ quả, trứng, sữa và hàng khô.' },
    @{ Field = 'Tiêu chuẩn kỹ thuật (Spec Sheet)'; Detail = 'Yêu cầu kích cỡ (size con/kg), độ tươi, tỷ lệ mạ băng tối đa cho phép và bao bì của từng mặt hàng.' },
    @{ Field = 'Dụng cụ kiểm tra tại khu nhận hàng'; Detail = 'Cân điện tử đã hiệu chuẩn, nhiệt kế đầu dò (Probe Thermometer), khay/rổ ráo nước và khu vực nhận hàng có mái che sạch sẽ.' },
    @{ Field = 'Đơn đặt hàng (PO) đã duyệt'; Detail = 'Số lượng và đơn giá đã chốt trước với nhà cung cấp để đối chiếu khi nhận.' }
)
$Checklist = @(
    'Tài liệu SOP Quy trình nhận hàng 5 bước cho Thủ kho và Bếp.',
    'Bảng tiêu chuẩn cảm quan và nhiệt độ nhận hàng (Receiving Quality Chart) cho 6 nhóm thực phẩm.',
    'Mẫu Biên bản từ chối nhận hàng / Ghi nhận thiếu cân trả hàng (Credit Memo Request).',
    'Checklist chứng từ đầu vào hợp lệ (Hóa đơn GTGT, Kiểm dịch, Bảng kê 01/TNDN).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quy trình nhận hàng thực phẩm tươi sống, kiểm tra cảm quan và hóa đơn đầu vào'
            Category = 'F&B, Nhà hàng, Khách sạn & Du lịch'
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
