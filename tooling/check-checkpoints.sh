#!/bin/bash
# Background staleness detector — notifies when STATUS.md is >60 min old
# across all projects. Install once per machine and schedule via cron:
#   */30 * * * * ~/bin/check-checkpoints.sh
#
# Set PROJECTS_ROOT env var or edit default below.

PROJECTS_ROOT="${PROJECTS_ROOT:-$HOME/projects}"

file_mtime() {
    stat -c %Y "$1" 2>/dev/null || stat -f %m "$1" 2>/dev/null || echo 0
}

for proj in "$PROJECTS_ROOT"/*/; do
    status_file="$proj/STATUS.md"
    if [ -f "$status_file" ]; then
        age_min=$(( ($(date +%s) - $(file_mtime "$status_file")) / 60 ))
        if [ "$age_min" -gt 60 ]; then
            # Swap the echo for your preferred notifier:
            #   Slack:   curl -X POST -H 'Content-Type: application/json' -d "{\"text\":\"[stale] $proj ($age_min min)\"}" "$SLACK_WEBHOOK"
            #   macOS:   osascript -e "display notification \"[stale] $proj ($age_min min)\" with title \"Checkpoints\""
            #   Linux:   notify-send "Checkpoints" "[stale] $proj ($age_min min)"
            echo "[stale] $proj ($age_min min since STATUS.md update)"
        fi
    fi
done
