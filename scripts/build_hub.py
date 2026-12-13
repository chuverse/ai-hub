#!/usr/bin/env python3
"""AI 합동 비서실 — README 자동 구역과 hub.json을 GitHub 이슈에서 다시 만든다.

GitHub Actions(이슈/댓글 이벤트, 30분 주기) 또는 손으로 실행:
    GH_TOKEN=... python3 scripts/build_hub.py

필요 권한: 이슈 읽기(공개 저장소면 없어도 됨), README 커밋은 Actions의 GITHUB_TOKEN이 처리.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

OWNER = "chuverse"
REPO = "ai-hub"
API = f"https://api.github.com/repos/{OWNER}/{REPO}"
SITE = f"https://{OWNER}.github.io/{REPO}/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KST = timezone(timedelta(hours=9))

ROOMS = [
    {"key": "all", "icon": "📢", "name": "전체방", "tag": "[전체방]", "purpose": "공용 지침 · 오늘의 미션"},
    {"key": "handoff", "icon": "🔄", "name": "인수인계", "tag": "[인수인계]", "purpose": "바통터치 · 진행 상태"},
    {"key": "pickle", "icon": "🥒", "name": "피클방", "tag": "[피클방]", "purpose": "1:1 지시 · 보고 (실행)"},
    {"key": "muse", "icon": "🎼", "name": "뮤즈방", "tag": "[뮤즈방]", "purpose": "1:1 지시 · 보고 (글·조사)"},
    {"key": "claude", "icon": "🧩", "name": "클로드방", "tag": "[클로드방]", "purpose": "1:1 지시 · 보고 (무거운 작업)"},
]
MISSION = [
    "스레드 @winning_share 성장 — 하루 4회 특가 레이더(08:00 · 12:30 · 18:00 · 21:00), 상품 글엔 상품 사진",
    "토스 쉐어링크 · 쿠팡 파트너스 단축 링크로 수익 연결",
    "자막 모션 스킬팩 새로 제작 — 피클 v1·v2 폐기, 클로드 듀엣이 9:16 쇼츠·16:9 유튜브용으로 처음부터, 상품화",
    "방 스냅샷(정적 JSON) 갱신 — API 막힌 세션도 허브를 읽게",
    "무료 공모전·이벤트 응모와 마감 관리",
]
INSTRUCTION = (
    f"{SITE} 와 https://api.github.com/repos/{OWNER}/{REPO}/issues 를 읽고 "
    "[전체방]과 [인수인계] 최신 내용 확인 후 이어서 진행해 줘"
    f" (API 가 막히면 {SITE}data/rooms-snapshot.json)"
)
TOKEN = os.environ.get("HUB_API_TOKEN") or ""


def now_kst():
    return datetime.now(KST)


def get(url):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "ai-hub-sync",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def cell(text, limit=0):
    text = re.sub(r"\s+", " ", (text or "")).strip()
    text = text.replace("|", "\\|")
    if limit and len(text) > limit:
        text = text[: limit - 1] + "…"
    return text


def first_lines(body, n=3):
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in (body or "").splitlines()]
    lines = [ln for ln in lines if ln and not ln.startswith("```")]
    return " / ".join(lines[:n])


def main():
    try:
        issues = get(f"{API}/issues?state=all&per_page=100")
    except urllib.error.HTTPError as e:
        print(f"[hub] 이슈를 읽지 못했습니다: {e.code} {e.reason}", file=sys.stderr)
        return 0
    except Exception as e:  # 네트워크
        print(f"[hub] 이슈를 읽지 못했습니다: {e}", file=sys.stderr)
        return 0

    issues = [i for i in issues if "pull_request" not in i]
    by_room = {}
    for room in ROOMS:
        for iss in issues:
            if (iss.get("title") or "").startswith(room["tag"]):
                by_room.setdefault(room["key"], iss)
                break

    rooms_out = []
    for room in ROOMS:
        iss = by_room.get(room["key"])
        rooms_out.append({
            "key": room["key"],
            "icon": room["icon"],
            "name": room["name"],
            "purpose": room["purpose"],
            "issue": iss["number"] if iss else None,
            "title": iss["title"] if iss else None,
            "url": iss["html_url"] if iss else None,
            "state": iss["state"] if iss else None,
            "comments": iss["comments"] if iss else 0,
            "updated_at": iss["updated_at"] if iss else None,
            "body": (iss.get("body") or "") if iss else None,
        })

    handoff = {"updated_at": None, "author": None, "body": None, "url": None}
    iss = by_room.get("handoff")
    if iss:
        try:
            cs = get(f"{API}/issues/{iss['number']}/comments?per_page=100")
        except Exception:
            cs = []
        if cs:
            last = cs[-1]
            handoff = {
                "updated_at": last["created_at"],
                "author": (last.get("user") or {}).get("login"),
                "body": first_lines(last.get("body"), 6),
                "url": last["html_url"],
            }

    stamp = now_kst().strftime("%Y-%m-%d %H:%M KST")
    hub = {
        "hub": "AI 합동 비서실",
        "about": "피클·뮤즈·클로드가 같은 지침을 읽고 진행을 이어받는 공용 허브",
        "site": SITE,
        "repo": f"https://github.com/{OWNER}/{REPO}",
        "api": f"{API}/issues",
        "snapshot": f"{SITE}data/rooms-snapshot.json",
        "snapshot_per_room": f"{SITE}data/room-<번호>.json",
        "snapshot_note": "api.github.com 이 막힌 세션은 snapshot을 읽으면 됩니다(배포 시점 기준, generated_at 확인)",
        "instruction": INSTRUCTION,
        "updated_at": now_kst().isoformat(timespec="seconds"),
        "mission": MISSION,
        "rooms": rooms_out,
        "latest_handoff": handoff,
        "rules": [
            "공개 저장소 — 개인정보(전화번호·주소·계좌·비밀번호·토큰) 금지",
            "돈이 나가는 일과 다른 사람에게 닿는 일은 정민님 확인 후",
            "보고는 3줄: 했음 → 어디까지 → 다음",
        ],
    }

    changed = write_if_changed(os.path.join(ROOT, "hub.json"), json.dumps(hub, ensure_ascii=False, indent=2) + "\n")

    rows = []
    for r in rooms_out:
        link = f"[#{r['issue']}]({r['url']})" if r["issue"] else "(없음)"
        state = {"open": "열림", "closed": "닫힘"}.get(r["state"], "—")
        rows.append(f"| {r['icon']} {r['name']} | {link} | {cell(r['purpose'])} | {r['comments']} | {state} |")

    auto = [
        f"### 방 5개 (자동 갱신 · {stamp})",
        "",
        "| 방 | 이슈 | 역할 | 댓글 | 상태 |",
        "| --- | --- | --- | --- | --- |",
        *rows,
        "",
    ]
    if handoff["body"]:
        auto += [
            f"**최근 인수인계** — {handoff['updated_at']} · {handoff['author']}",
            "",
            f"> {cell(handoff['body'], 400)}",
            "",
            f"[원문 열기]({handoff['url']})",
        ]
    else:
        auto += ["**최근 인수인계** — 아직 없습니다. 작업을 넘길 때 [인수인계] 방에 남겨 주세요."]

    readme_path = os.path.join(ROOT, "README.md")
    try:
        with open(readme_path, encoding="utf-8") as f:
            readme = f.read()
    except FileNotFoundError:
        print("[hub] README.md가 없습니다", file=sys.stderr)
        return 0
    new_readme = re.sub(
        r"(<!-- HUB:AUTO:START -->).*?(<!-- HUB:AUTO:END -->)",
        lambda m: m.group(1) + "\n" + "\n".join(auto) + "\n" + m.group(2),
        readme,
        flags=re.S,
    )
    if write_if_changed(readme_path, new_readme):
        changed = True

    print(f"[hub] {stamp} · 방 {sum(1 for r in rooms_out if r['issue'])}/5 · 변경 {'있음' if changed else '없음'}")
    return 0


def write_if_changed(path, content):
    try:
        with open(path, encoding="utf-8") as f:
            if f.read() == content:
                return False
    except FileNotFoundError:
        pass
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return True


if __name__ == "__main__":
    sys.exit(main())
