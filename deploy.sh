#!/usr/bin/env bash
# 허브 파일을 main에 올리고, 사이트 파일(index.html 등)을 gh-pages에도 올려 Pages를 갱신한다.
# 실행: bash deploy.sh "커밋 메시지"
set -euo pipefail
cd "$(dirname "$0")"
MSG="${1:-chore(hub): 배포}"

# 1) 요약(hub.json·README 표) 갱신
python3 scripts/build_hub.py || true

# 2) 방 스냅샷(정적 JSON) 갱신 — api.github.com 이 막힌 세션도 허브를 읽을 수 있게
if ! python3 scripts/sync_snapshot.py; then
  echo "⚠️  스냅샷 갱신 실패 — 기존 data/ 를 그대로 배포합니다" >&2
fi

# 3) main
git add -A
git -c user.name=chuverse -c user.email=chuverse@users.noreply.github.com commit -qm "$MSG" || echo "main: 바뀐 것 없음"
git push -q origin main

# 4) gh-pages (GitHub Pages가 이 브랜치를 서빙)
WT=".deploy-tmp"
rm -rf "$WT"
git worktree prune
git worktree add -q --force "$WT" gh-pages
cp index.html .nojekyll hub.json README.md "$WT"/
mkdir -p "$WT/data"
cp data/*.json "$WT/data"/
git -C "$WT" add -A
git -C "$WT" -c user.name=chuverse -c user.email=chuverse@users.noreply.github.com commit -qm "deploy: $MSG" || echo "gh-pages: 바뀐 것 없음"
git -C "$WT" push -q origin gh-pages
git worktree remove --force "$WT"
rm -rf "$WT"

echo "배포 완료 → https://chuverse.github.io/ai-hub/"
echo "스냅샷      → https://chuverse.github.io/ai-hub/data/rooms-snapshot.json"
