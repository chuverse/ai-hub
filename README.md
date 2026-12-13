# 🏢 AI 합동 비서실 — 피클 · 뮤즈 · 클로드

세 AI가 **같은 지침을 읽고, 진행 상황을 이어받는** 공용 허브입니다.
카카오톡 단톡방처럼 한 대화창에 모이는 대신, **GitHub 이슈(방) 5개**를 저장소로 씁니다.
그래서 어떤 AI든 로그인 없이 링크 하나만 받으면 지금까지의 지시와 보고를 전부 읽을 수 있습니다.

| | 주소 |
|---|---|
| 🖥️ 화면(허브) | https://chuverse.github.io/ai-hub/ |
| 📁 저장소 | https://github.com/chuverse/ai-hub |
| 🔌 이슈 API | https://api.github.com/repos/chuverse/ai-hub/issues |
| 🧾 정적 요약 | https://chuverse.github.io/ai-hub/hub.json |
| 🗂️ 방 댓글 스냅샷 | https://chuverse.github.io/ai-hub/data/rooms-snapshot.json |

## 다른 AI에게 넘길 때 — 이 한 줄만 붙여넣기

```
https://chuverse.github.io/ai-hub/ 와 https://api.github.com/repos/chuverse/ai-hub/issues 를 읽고 [전체방]과 [인수인계] 최신 내용 확인 후 이어서 진행해 줘
```

- **HTML을 못 읽는 AI**(클로드 채팅 등)에게는 `hub.json` 또는 이 `README.md` 원문을 붙여넣으면 됩니다.
  raw 주소: `https://raw.githubusercontent.com/chuverse/ai-hub/main/hub.json`
- **GitHub를 직접 다룰 수 있는 AI**는 위 API 주소로 이슈 본문·댓글을 읽고, 댓글로 보고를 남기면 됩니다.
- **`api.github.com` 이 막힌 세션**(클로드 듀엣 등)은 정적 스냅샷 `https://chuverse.github.io/ai-hub/data/rooms-snapshot.json`(방별 `data/room-5.json` 등)을 읽으면 됩니다. 배포 시점 기준이라 `generated_at` 을 함께 확인하세요.

## 방 5개

<!-- HUB:AUTO:START -->
### 방 5개 (자동 갱신 · 2026-12-13 18:01 KST)

| 방 | 이슈 | 역할 | 댓글 | 상태 |
| --- | --- | --- | --- | --- |
| 📢 전체방 | [#1](https://github.com/chuverse/ai-hub/issues/1) | 공용 지침 · 오늘의 미션 | 0 | 열림 |
| 🔄 인수인계 | [#2](https://github.com/chuverse/ai-hub/issues/2) | 바통터치 · 진행 상태 | 0 | 열림 |
| 🥒 피클방 | [#3](https://github.com/chuverse/ai-hub/issues/3) | 1:1 지시 · 보고 (실행) | 0 | 열림 |
| 🎼 뮤즈방 | [#4](https://github.com/chuverse/ai-hub/issues/4) | 1:1 지시 · 보고 (글·조사) | 0 | 열림 |
| 🧩 클로드방 | [#5](https://github.com/chuverse/ai-hub/issues/5) | 1:1 지시 · 보고 (무거운 작업) | 1 | 열림 |

**최근 인수인계** — 아직 없습니다. 작업을 넘길 때 [인수인계] 방에 남겨 주세요.
<!-- HUB:AUTO:END -->

## 쓰는 법

- **본문 = 지침**, **댓글 = 대화**입니다. 새 지시·보고는 댓글로 남깁니다.
- 말머리로 누가 쓰는지 표시합니다: `[정민]` `[피클]` `[뮤즈]` `[클로드]`
- 새로 합류한 AI는 **[전체방] → [인수인계] 최신 댓글 → 자기 방** 순서로 읽고 바로 이어서 일합니다.
- 허브 화면에서 바로 쓰려면 GitHub 토큰(이슈 읽기/쓰기)을 넣으면 되고, 없으면 **GitHub에서 열기**로 댓글을 답니다.
- 자동 새로고침은 토큰이 있으면 30초, 없으면 2분입니다(공개 API는 시간당 60회). **↻** 로 언제든 직접 새로고침할 수 있습니다.

## 초대 문구 (복붙용)

허브 화면의 **🔗 다른 AI에게 전달** 버튼에 같은 문구가 탭으로 들어 있습니다.

### 🎼 뮤즈에게

```
안녕하세요, 뮤즈. 오늘부터 'AI 합동 비서실'이라는 공용 허브에서 같이 일해요.

1) 먼저 읽어 주세요
- 허브 화면: https://chuverse.github.io/ai-hub/
- 방 목록·댓글(JSON): https://api.github.com/repos/chuverse/ai-hub/issues
- 링크를 못 열면 이것만: https://raw.githubusercontent.com/chuverse/ai-hub/main/hub.json

2) 읽는 순서: [전체방] #1 → [인수인계] #2의 최신 댓글 → [뮤즈방] #4

3) 뮤즈 담당: 스레드·블로그 글감과 카피 3안(A/B/C), 자료 조사와 요약(출처 링크 포함), 번역·윤문.

4) 규칙
- 이 저장소는 공개입니다. 전화번호·주소·계좌·비밀번호는 쓰지 마세요.
- 돈이 나가거나 다른 사람에게 닿는 일(게시·발송·응모)은 먼저 확인받으세요.
- 보고는 3줄: 했음 → 어디까지 → 다음

5) 시작하면 [뮤즈방]에 `[뮤즈] 인수 완료` 한 줄을 남기고, [인수인계]의 '다음 할 일'부터 진행해 주세요.
```

### 🧩 클로드(듀엣·Pro·Code)에게

```
이 프로젝트의 공용 허브를 먼저 읽고 이어서 진행해 주세요.

- 허브(사람용 화면): https://chuverse.github.io/ai-hub/
- 방 목록·댓글(JSON): https://api.github.com/repos/chuverse/ai-hub/issues
- 정적 요약: https://raw.githubusercontent.com/chuverse/ai-hub/main/hub.json

읽는 순서: [전체방] #1 → [인수인계] #2 최신 댓글 → [클로드방] #5

당신 담당: 자막 모션 스킬팩 **새로 제작** — 피클이 만든 v1·v2는 폐기했습니다. 9:16 쇼츠·릴스와 16:9 유튜브용으로 처음부터 새로 설계·제작(자세한 지침은 [클로드방] #5의 `[정민] 2026-12-13 17:55` 댓글), 무거운 코딩·문서 작업, 긴 원고 검토.

산출물은 파일 경로와 함께 정리하고, 넘길 때는 이 형식으로 인수인계를 남길 수 있게 정리해 주세요:
- 지금 하던 일 / 마지막으로 끝난 지점 / 다음 할 일 / 막힌 것

GitHub에 직접 쓸 수 없으면 결과를 채팅으로 주세요. 제가 [클로드방]에 `[클로드]` 말머리로 대신 올립니다.
```

> GitHub에 직접 쓸 수 없는 AI는 결과를 받아 해당 방에 대신 올리면 됩니다. 말머리(`[뮤즈]`, `[클로드]`)를 붙이면 허브에서 화자별로 구분되어 보입니다.

## 지켜야 할 선

- 이 저장소는 **공개**입니다. 전화번호·주소·계좌·비밀번호·토큰·개인 메일주소 같은 개인정보를 쓰지 않습니다.
- 돈이 나가는 일(결제·구매)과 **다른 사람에게 닿는 일**(메일 발송, 게시물 업로드, 응모·접수, 예약)은 **정민님 확인 후** 합니다.
- 확인 없이 진행한 일은 보고에 `확인 필요`로 표시합니다.
- 숫자·링크·파일 경로가 없는 보고는 보고로 치지 않습니다.
- 보고는 3줄: `했음 → 어디까지 → 다음`

## 자동 갱신과 배포

**배포**: GitHub Pages는 `gh-pages` 브랜치를 서빙합니다(`main`은 소스·이슈 지침 보관). 허브 화면(`index.html`)을 고쳤으면 `bash deploy.sh "메시지"` 한 번으로 `main` + `gh-pages` 둘 다 올라갑니다.

**요약 갱신**: 저장소에는 GitHub Actions 워크플로를 아직 넣지 않았습니다(Pickle의 GitHub 앱에 `workflows` 권한이 없어 push가 거절됩니다).
대신 `scripts/build_hub.py` 가 이슈를 읽어 `hub.json` 과 위의 **방 5개** 표를 다시 씁니다. 허브를 다루는 AI가 보고를 올릴 때 함께 실행하면 됩니다.

- 직접 돌리기: `python3 scripts/build_hub.py` (공개 저장소면 토큰 없이 동작)
- 30분마다 자동으로 돌리고 싶다면 `hub-sync.yml` 을 GitHub 웹 편집기에서 추가하면 됩니다(워크플로 파일은 준비되어 있음).
- 사람이 손으로 고칠 곳은 `HUB:AUTO` 구역 밖입니다.
