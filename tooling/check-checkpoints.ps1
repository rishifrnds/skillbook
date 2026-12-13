# Background staleness detector — Windows variant.
# Notifies when STATUS.md is >60 min old across all projects.
# Install by saving to a known path (e.g., C:\Users\<you>\bin\check-checkpoints.ps1)
# and registering via Task Scheduler on a 30-minute trigger.
#
# Set $env:PROJECTS_ROOT or edit default below.

$root = if ($env:PROJECTS_ROOT) { $env:PROJECTS_ROOT } else { "E:\code" }

Get-ChildItem $root -Directory | ForEach-Object {
    $status = Join-Path $_.FullName "STATUS.md"
    if (Test-Path $status) {
        $age = [int]((Get-Date) - (Get-Item $status).LastWriteTime).TotalMinutes
        if ($age -gt 60) {
            # Swap the Write-Host for your preferred notifier:
            #   Toast notification (Windows 10+):
            #     New-BurntToastNotification -Text "[stale] $($_.FullName) ($age min)"
            #   Email, Slack webhook, etc.
            Write-Host "[stale] $($_.FullName) ($age min)"
        }
    }
}
