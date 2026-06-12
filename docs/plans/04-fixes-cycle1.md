# Fixes — Cycle 1

수정 없음. 첫 빌드가 무버그로 통과.

설계 시 미리 막아둔 흔한 함정:
- Canvas DPR 대응: `setTransform(DPR, 0, 0, DPR, 0, 0)` 명시. 모바일 / 레티나 흐림 방지.
- Pointer Events API 단일 경로: 마우스·터치·펜 통합. `touch-action: none` 으로 모바일 스크롤 방해 제거.
- 대칭 차수·반사·색·굵기 모두 stroke 객체에 함께 저장 → undo·resize 후 재렌더 일관성.
- 단축키 `e.target.tagName` 검사로 input 포커스 시 무시.
- 모달 ESC + 배경 클릭 닫기.
- `prefers-reduced-motion` 시 transition 제거.
- 시스템 폰트만 사용 → 헤드리스에서 외부 폰트 로드 실패로 인한 console warning 0.
- `<a download>` 로컬 PNG, 외부 통신 0.
