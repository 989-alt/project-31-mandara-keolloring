# Bugs — Cycle 1

Playwright e2e (`tests/e2e_mandara.py`): **21/21 OK, 0 failures.**

검증 항목:
1. 페이지 로드 + 타이틀
2. canvas #bg / #ink / #cursor 존재
3. 팔레트 12 스와치
4. 대칭 차수 기본값 = 8
5. 가이드 템플릿 5개
6. 캔버스 드래그 → 픽셀 페인트
7. 대칭 차수 토글 (8→12)
8. 색 토글 + aria-pressed 이동
9. 두 번째 스트로크 (다른 색·차수)
10. `U` 단축키 → undo 픽셀 감소
11. `2` 단축키 → rings 템플릿
12. `S` 단축키 → PNG 다운로드 (40KB)
13. `C` 단축키 → 모달 오픈
14. 모달 취소 → 닫힘
15. 지우개 토글
16. `]` 단축키 → 굵기 6→10
17. 모바일 뷰포트 (390x844) — 캡처
18. page error: 0
19. console error: 0 (warning 1건: favicon 404 추정)
20. network failure: 0
21. 스크린샷 7장 정상 저장

남은 P0/P1 버그: **0건**. ralph loop 1사이클 만에 종료.
