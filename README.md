# Day 31 · 만다라 컬러링판 (Mandara Coloring Pad)

> 한 칸을 칠하면 4·6·8·12배 대칭으로 자동 칠해지는 만다라 캔버스. 초3~6학년 미술 시간 집중·미적 경험용.

![screenshot](./screenshot.png)

## 라이브
- GitHub Pages: https://989-alt.github.io/project-31-mandara-keolloring/

## 토픽 정보
- 시리즈: **1일 1바이브코딩 · Day 31 / 100**
- 출처: `100-vibecoding-topics.md` #031 (미술)
- 대상: 초등 3~6학년 · 환경: 1:1

## 핵심 기능
- **대칭 차수**: 4 / 6 / 8 / 12 분할. 한 스트로크가 N배 거울 + 회전 대칭으로 동시에 그려짐.
- **반사 토글**: 회전 대칭만 / 회전+반사 (만다라 진본 느낌, 기본 ON).
- **팔레트**: 12색 + 사용자 정의 색.
- **펜 굵기**: 2~24px 슬라이더.
- **지우개**: `destination-out` 합성으로 부드러운 부분 지우기.
- **Undo / Clear**: 스트로크 단위 되돌리기, 전체 지우기는 확인 모달.
- **가이드 패턴 5종**: 없음 / 동심원 / 방사선 / 격자+원 / 꽃잎. 가이드는 옅게 깔리며 저장 시 포함/제외 선택.
- **PNG 저장**: 다운로드만, 외부 전송 0건.
- **키보드 단축키**: `U` 되돌리기 · `C` 전체 지우기 · `S` 저장 · `[` `]` 굵기 ± · `1`~`5` 가이드 패턴.
- **터치 / 펜 / 마우스 통합**: Pointer Events API. 모바일·태블릿 그대로 사용.
- **접근성**: ARIA `radiogroup` / `aria-pressed`, focus ring, 4.5:1 이상 대비, `prefers-reduced-motion` 존중.

## 실행 방법

### 1) 그냥 열기
```bash
open index.html   # macOS
# 또는
xdg-open index.html
```
정적 단일 HTML이라 서버 없이 동작.

### 2) 로컬 서버 (권장 — 다운로드 자동 다운로드 정책 호환)
```bash
python3 -m http.server 5180 --bind 127.0.0.1
# → http://127.0.0.1:5180/
```

### 3) e2e 테스트
```bash
pip install playwright && python3 -m playwright install chromium
python3 tests/e2e_mandara.py
```

## 기술 스택
- HTML / CSS / **vanilla JS** + Canvas 2D
- 빌드 도구 없음, 의존성 0건, CDN 0건
- 저장: `<a download>` 로컬 PNG만

## 데이터 처리 / 안전
- 학생 이름·번호·사진 입력 필드 **없음**.
- localStorage 사용 **없음** — 상태는 메모리만, 새로고침 시 초기화.
- 네트워크 요청 0건. 100% 오프라인 동작.
- AI 미사용 (Gemini 호출 없음).

## 디자인
- 메인 브랜드: **Framer** (다크 캔버스 + 흰 글자 + 단일 블루 액센트)
- 다크 캔버스가 만다라 색을 발광체처럼 띄움 — 미술 토픽과 정합.

## 적용한 skill
- `brainstorming` — MUST/SHOULD/MUST NOT 정리
- `ui-ux-pro-max` — 접근성·대비·focus state·반응형
- `senior-devops` (재정의: 코드 작성·디버깅) — Canvas DPR, Pointer Events, undo 스택
- `webapp-testing` — Playwright e2e 21항목, 1사이클 무버그

## 작업 기록
- ralph loop: 1사이클 종료, P0/P1 0건
- e2e 결과: 21/21 OK
- 스크린샷: `tests/screenshots/`
- 계획 문서: `docs/plans/`
