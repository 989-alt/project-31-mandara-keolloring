# UI/UX 설계 — Framer 브랜드 적용

## 브랜드 선택
**Framer** — 검정 캔버스 + 흰 글자 + 단일 블루 액센트.

만다라는 "검은 도화지에 그리는 빛"의 느낌이 가장 어울린다. Framer의 다크 캔버스(`#090909`) 위에 컬러 스트로크를 얹으면 색이 반짝이는 효과가 자연스럽게 살고, 학생 시선이 도구가 아닌 작업에 집중된다. RunwayML(보조)도 다크 무드라 정합.

## 색 토큰 (Framer 발췌)
- canvas `#090909` — 페이지 배경
- surface-1 `#141414` — 도구 패널, 카드
- surface-2 `#1c1c1c` — 호버/선택 상태
- ink `#ffffff` — 본문 텍스트
- ink-muted `#999999` — 보조 텍스트
- accent-blue `#0099ff` — 포커스 링, 선택 상태(단일 시그널)
- hairline `#262626` — 1px 보더
- 팔레트 12색(만다라 사용자용): 흰/노랑/주황/빨강/핑크/마젠타/보라/파랑/하늘/민트/초록/검정

## 타이포
- 시스템 산세리프: `-apple-system, "Segoe UI", "Pretendard Variable", Inter, "Apple SD Gothic Neo", "Noto Sans KR", sans-serif`
- GT Walsheim 미사용(브랜드 폰트 없음) — Framer Style Guide 권장 fallback 사용.
- 헤드라인: 28px / weight 600 / letter-spacing -0.02em (Framer 압축감 축소판).
- 본문: 14~15px / weight 400 / line-height 1.4.
- 버튼: 13px / weight 500.

## 화면 구조
```
+--------------------------------------------------+
|  TOPBAR  ( wordmark 만다라 31 · day 31 · 도움 )    |
+--------+-----------------------------------------+
| TOOLS  |               CANVAS                    |
| panel  |          (정사각형, 90vmin)             |
| 240px  |                                          |
+--------+-----------------------------------------+
|        STATUS BAR  (단축키 안내)                  |
+--------------------------------------------------+
```

데스크탑(>=900px): 좌측 도구 패널 + 우측 캔버스 (2열).
모바일(<900px): 도구 패널이 상단으로 이동, 캔버스 전폭.

## 컴포넌트 매핑 (Framer 토큰)
- **TopBar**: `top-nav` — 56px, canvas 배경, body-sm 텍스트.
- **도구 패널**: `pricing-card` 변형 — surface-1, rounded-xl(20px), padding 20px.
- **세그먼티드 컨트롤(대칭 차수)**: `pricing-tab-default` / `pricing-tab-selected`. 선택 = surface-2 lift.
- **색 스와치**: 32px circle, focus 시 accent-blue 1px ring + 2px offset.
- **굵기 슬라이더**: 네이티브 `<input type="range">` 다크 테마 커스텀.
- **버튼(저장)**: `button-primary` — 흰 필 pill, 100px rounded.
- **버튼(보조/clear)**: `button-secondary` — surface-1 pill.
- **템플릿 카드**: 작은 미리보기 + 라벨. 선택 = accent-blue ring.

## 접근성 (a11y)
- 모든 인터랙티브 요소에 `aria-label` (한글).
- 색 스와치는 `aria-pressed` + 색 이름 텍스트 노출.
- 색만으로 선택 표시 X — 항상 ring + tick mark.
- 본문 대비: ink(#fff) on canvas(#090909) = 19.27:1, ink-muted(#999) on canvas = 5.96:1 — 모두 AA 통과.
- 포커스 링: `outline: 2px solid #0099ff; outline-offset: 2px;` 전역.
- `prefers-reduced-motion` 시 transition 무효화.
- 키보드: Tab 순서가 시각 순서와 일치. Enter/Space 활성화.
- 캔버스에는 보조 텍스트로 "터치/드래그하여 그리기" 설명.

## 모션
- 패널 hover: 150ms ease background-color만 (transform X — Framer Don't 준수).
- 색 스와치 선택: 200ms ring scale.
- 캔버스 위 draw 자체는 즉시 (60fps 픽셀 페인트).

## 디자인 vs UI/UX 가이드 충돌 시
- design.md 우선. 예: ui-ux-pro-max는 `no-emoji-icons` 권장 — Framer는 SVG/벡터 선호 → 일치. 충돌 없음.
- ui-ux-pro-max `style-match` 권장(미술 = 부드럽고 풍부): Framer dark canvas는 "갤러리" 느낌으로 미술 토픽과 정합.
