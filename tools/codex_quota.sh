#!/bin/zsh
# Prints Codex PG weekly usage from the newest Codex session log that has a rate-limit record.
for f in $(ls -t ~/.codex/sessions/*/*/*/*.jsonl ~/.codex/archived_sessions/*.jsonl 2>/dev/null | head -40); do
  l=$(grep -o '"primary":{"used_percent":[0-9.]*,"window_minutes":[0-9]*,"resets_at":[0-9]*' "$f" | tail -1)
  [ -n "$l" ] && break
done
[ -z "$l" ] && { echo "no rate-limit record found"; exit 1; }
u=${${l#*used_percent\":}%%,*}; r=${l##*resets_at\":}
echo "codex weekly used ${u}% (left $((100-${u%.*}))%), resets $(date -r $r '+%a %d %b %H:%M'), from $(basename $f)"
