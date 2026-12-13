#!/usr/bin/env bash
# AI 합동 비서실 — 저장소 생성부터 Pages 공개까지 한 번에.
# 실행:  bash setup.sh
# 사전 조건: gh 로그인(chuverse), 저장소 생성 권한(administration/repository_creation)
set -euo pipefail
cd "$(dirname "$0")"

REPO="chuverse/ai-hub"
SITE="https://chuverse.github.io/ai-hub/"
DESC="피클·뮤즈·클로드 AI 합동 비서실 공용 허브"

say() { printf '\n\033[1m▶ %s\033[0m\n' "$*"; }

say "1/6 저장소 확인"
if gh repo view "$REPO" >/dev/null 2>&1; then
  echo "이미 있음 — 재사용합니다."
else
  if ! gh repo create "$REPO" --public --description "$DESC" 2>/tmp/aihub-create.err; then
    cat /tmp/aihub-create.err >&2
    echo "!! 저장소를 만들 수 없습니다. github.com/new 에서 '$REPO' 를 빈 저장소로 만든 뒤 다시 실행하세요." >&2
    exit 2
  fi
  echo "생성 완료"
fi
gh repo edit "$REPO" --description "$DESC" --enable-issues >/dev/null 2>&1 || true

say "2/6 코드 올리기"
[ -d .git ] || git init -q -b main
git add -A
git -c user.name="chuverse" -c user.email="chuverse@users.noreply.github.com" \
    commit -q -m "feat(hub): AI 합동 비서실 허브 (채팅방 UI + 이슈 5개 + 자동 요약)" || echo "커밋할 변경 없음"
git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/$REPO.git"
git branch -M main
git push -u origin main 2>/dev/null || git push -u origin main --force   # 빈 저장소 자동 README만 덮어쓰기

say "3/6 라벨"
for l in "room:1D76DB:허브의 방" "room-all:0E8A16:전체방" "room-handoff:D93F0B:인수인계" \
         "room-pickle:5319E7:피클방" "room-muse:C2E0C6:뮤즈방" "room-claude:FBCA04:클로드방" \
         "guideline:8B949E:공용 지침"; do
  IFS=: read -r name color desc <<<"$l"
  gh label create "$name" --color "$color" --description "$desc" --force >/dev/null 2>&1 || true
done

say "4/6 방(이슈) 5개"
create_room() { # $1 title  $2 body file  $3 room label
  local title="$1" file="$2" label="$3"
  if gh issue list -R "$REPO" --state all --limit 100 --json title \
       -q '.[].title' | grep -qxF "$title"; then
    echo "· 이미 있음: $title"
  else
    gh issue create -R "$REPO" --title "$title" --body-file "$file" --label room --label "room-$label" >/dev/null
    echo "· 생성: $title"
  fi
}
create_room "[전체방] 공용 지침 · 오늘의 미션" rooms/01-all.md all
create_room "[인수인계] 바통터치 · 진행 상태"      rooms/02-handoff.md handoff
create_room "[피클방] 1:1 지시 · 보고"            rooms/03-pickle.md pickle
create_room "[뮤즈방] 1:1 지시 · 보고"            rooms/04-muse.md muse
create_room "[클로드방] 1:1 지시 · 보고"          rooms/05-claude.md claude

say "5/6 GitHub Pages 켜기"
PAGES_JSON='{"source":{"branch":"main","path":"/"}}'
if gh api "repos/$REPO/pages" >/dev/null 2>&1; then
  printf '%s' "$PAGES_JSON" | gh api -X PUT "repos/$REPO/pages" --input - >/dev/null
  echo "Pages 갱신"
else
  printf '%s' "$PAGES_JSON" | gh api -X POST "repos/$REPO/pages" --input - >/dev/null
  echo "Pages 생성"
fi

say "6/6 요약 만들고 확인"
python3 scripts/build_hub.py || true
git add -A
git -c user.name="chuverse" -c user.email="chuverse@users.noreply.github.com" \
    commit -q -m "chore(hub): 방 번호·인수인계 반영" || true
git push -q || true

echo
echo "저장소 : https://github.com/$REPO"
echo "허브   : $SITE"
echo "방 목록 :"
gh issue list -R "$REPO" --state all --limit 20 --json number,title,url \
  -q '.[] | "  #\(.number)  \(.title)\n        \(.url)"'

printf '\nPages 첫 배포를 기다리는 중'
for _ in $(seq 1 20); do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$SITE" || true)
  if [ "$code" = "200" ]; then printf '\n✅ %s → 200 OK\n' "$SITE"; exit 0; fi
  printf '.'
  sleep 10
done
printf '\n아직 200이 아닙니다. 1~2분 뒤 %s 를 다시 확인하세요.\n' "$SITE"
