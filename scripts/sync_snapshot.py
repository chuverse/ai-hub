#!/usr/bin/env python3
"""AI 합동 비서실 — 방 스냅샷(정적 JSON) 생성기.

이슈 #1~#5의 본문과 댓글을 모두 받아 `data/` 아래에 정적 JSON으로 굽는다.
GitHub API(api.github.com)가 막힌 세션(클로드 듀엣 등)도 허브 페이지에서
방 내용을 읽을 수 있게 하는 것이 목적이다.

실행:
    python3 scripts/sync_snapshot.py            # gh CLI(로그인 상태) 우선
    python3 scripts/sync_snapshot.py --api      # api.github.com 을 직접 호출

만들어지는 파일:
    data/rooms-snapshot.json   전체(5개 방 + 댓글)
    data/room-1.json ~ room-5.json   방별
"""
import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

OWNER = "chuverse"
REPO = "ai-hub"
API = f"https://api.github.com/repos/{OWNER}/{REPO}"
SITE = f"https://{OWNER}.github.io/{REPO}/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data")
KST = timezone(timedelta(hours=9))
TOKEN = os.environ.get("HUB_API_TOKEN") or os.environ.get("GH_TOKEN") or ""


def now_kst():
    return datetime.now(KST)


def _http(path):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "ai-hub-snapshot",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request(path, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def _gh(path):
    """gh CLI 로 받는다(로그인 세션 사용). path 예: repos/o/r/issues?state=all"""
    out = subprocess.run(
        ["gh", "api", "--paginate", path],
        capture_output=True, text=True, timeout=60,
    )
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip()[:300] or "gh api 실패")
    txt = out.stdout.strip()
    # --paginate 는 페이지를 이어 붙여 여러 JSON 문서를 낼 수 있다.
    dec = json.JSONDecoder()
    items, i = [], 0
    while i < len(txt):
        while i < len(txt) and txt[i] in " \n\r\t":
            i += 1
        if i >= len(txt):
            break
        obj, i = dec.raw_decode(txt, i)
        if isinstance(obj, list):
            items.extend(obj)
        else:
            items.append(obj)
    return items


def get(path, use_api=False):
    # path: "repos/o/r/issues?state=all&per_page=100"
    if use_api:
        return _http(f"https://api.github.com/{path}")
    try:
        return _gh(path)
    except Exception as e:
        print(f"[snapshot] gh 실패 → API 로 재시도: {e}", file=sys.stderr)
        return _http(f"https://api.github.com/{path}")


def pick_issue(iss):
    return {
        "number": iss["number"],
        "title": iss.get("title"),
        "state": iss.get("state"),
        "url": iss.get("html_url"),
        "created_at": iss.get("created_at"),
        "updated_at": iss.get("updated_at"),
        "comments": iss.get("comments", 0),
        "body": iss.get("body") or "",
    }


def pick_comment(c):
    return {
        "id": c.get("id"),
        "author": (c.get("user") or {}).get("login"),
        "created_at": c.get("created_at"),
        "updated_at": c.get("updated_at"),
        "url": c.get("html_url"),
        "body": c.get("body") or "",
    }


def main():
    use_api = "--api" in sys.argv
    try:
        issues = [i for i in get(f"repos/{OWNER}/{REPO}/issues?state=all&per_page=100", use_api)
                  if "pull_request" not in i]
    except Exception as e:
        print(f"[snapshot] 이슈를 읽지 못했습니다: {e}", file=sys.stderr)
        return 1

    if not issues:
        print("[snapshot] 이슈가 없습니다", file=sys.stderr)
        return 1

    # 방(이슈) 번호 순으로, 번호 = 1..5 가정하지 않고 실제 번호를 쓴다.
    issues.sort(key=lambda i: i["number"])
    rooms, total_comments = [], 0
    for iss in issues:
        n = iss["number"]
        try:
            cs = get(f"repos/{OWNER}/{REPO}/issues/{n}/comments?per_page=100", use_api)
        except Exception as e:
            print(f"[snapshot] #{n} 댓글을 읽지 못했습니다: {e}", file=sys.stderr)
            cs = []
        room = {"issue": pick_issue(iss), "comments": [pick_comment(c) for c in cs]}
        rooms.append(room)
        total_comments += len(room["comments"])
        with open(os.path.join(OUT, f"room-{n}.json"), "w", encoding="utf-8") as f:
            json.dump({"generated_at": now_kst().isoformat(timespec="seconds"),
                       "site": SITE, "source": f"{API}/issues/{n}", **room},
                      f, ensure_ascii=False, indent=2)
            f.write("\n")

    snap = {
        "generated_at": now_kst().isoformat(timespec="seconds"),
        "site": SITE,
        "repo": f"https://github.com/{OWNER}/{REPO}",
        "source": f"{API}/issues (+ comments)",
        "howto": "api.github.com 이 막힌 세션은 이 파일(과 data/room-<번호>.json)을 읽으면 됩니다. "
                 "generated_at 이후의 댓글은 없을 수 있습니다.",
        "counts": {"rooms": len(rooms), "comments": total_comments},
        "rooms": rooms,
    }
    with open(os.path.join(OUT, "rooms-snapshot.json"), "w", encoding="utf-8") as f:
        json.dump(snap, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"[snapshot] {snap['generated_at']} · 방 {len(rooms)}개 · 댓글 {total_comments}건 → data/")
    for r in rooms:
        print(f"  - room-{r['issue']['number']}.json  {r['issue']['title']}  댓글 {len(r['comments'])}")
    return 0


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    sys.exit(main())
