#!/usr/bin/env bash
set -u
R=chuverse/ai-hub
cd "$(dirname "$0")"

for l in "room:1D76DB:허브의 방" "room-all:0E8A16:전체방" "room-handoff:D93F0B:인수인계" \
         "room-pickle:5319E7:피클방" "room-muse:C2E0C6:뮤즈방" "room-claude:FBCA04:클로드방" \
         "guideline:8B949E:공용 지침"; do
  n=${l%%:*}; rest=${l#*:}; c=${rest%%:*}; d=${rest#*:}
  if gh label create "$n" -R "$R" --color "$c" --description "$d" --force >/dev/null 2>&1; then
    echo "label ok: $n"
  else
    echo "label FAIL: $n"
  fi
done

echo "--- issues ---"
gh issue create -R "$R" --title "[전체방] 공용 지침 · 오늘의 미션" --body-file rooms/01-all.md --label room --label room-all --label guideline
gh issue create -R "$R" --title "[인수인계] 바통터치 · 진행 상태" --body-file rooms/02-handoff.md --label room --label room-handoff
gh issue create -R "$R" --title "[피클방] 1:1 지시 · 보고" --body-file rooms/03-pickle.md --label room --label room-pickle
gh issue create -R "$R" --title "[뮤즈방] 1:1 지시 · 보고" --body-file rooms/04-muse.md --label room --label room-muse
gh issue create -R "$R" --title "[클로드방] 1:1 지시 · 보고" --body-file rooms/05-claude.md --label room --label room-claude
