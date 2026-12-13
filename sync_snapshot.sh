#!/usr/bin/env bash
# 방 스냅샷(정적 JSON)만 다시 굽는다. 배포까지 하려면 deploy.sh 를 쓴다.
#   bash sync_snapshot.sh          → gh CLI(로그인) 로 받아 data/ 갱신
#   bash sync_snapshot.sh --api    → api.github.com 직접 호출
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/sync_snapshot.py "$@"
