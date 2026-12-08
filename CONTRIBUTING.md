# 팀 협업 안내 (CONTRIBUTING)

이 저장소는 TCB–GRT 교육용 장비 시뮬레이션 프로젝트입니다.

## 수정 절차

1. Issue에 개선하거나 수정할 내용을 기록합니다.
2. `main`에서 `feature/이름` 또는 `fix/이름` 브랜치를 생성합니다.
3. 코드·CAD·분석 자료 수정 후 동작을 확인합니다.
4. 변경 목적과 검증 결과를 Pull Request 설명에 적습니다.
5. 팀원이 변경 내용을 확인한 후 `main`에 반영합니다.

## 추천 역할 분담

- 장비/CAD: 본딩 헤드, 정렬 스테이지 및 프로브 움직임 검토
- 제어/시뮬레이터: HTML UI, 물리 모델, 센서 오류 및 인터록
- 분석/검증: 27개 FEA 조회, GRT 입력 데이터 처리, 테스트
- 문서/시연: README, CHANGELOG, 보고서, 데모 영상 링크

실제 담당자는 팀 내부 협의로 결정합니다.

## 검증 기록

- `validation/test_v4.py`: Playwright + Chromium, WebGL 비활성
- `validation/test_results_v4.json`: 기존 23개 시험 결과
- 실제 3D WebGL·CAD 충돌·실측 GRT는 별도 검증이 필요합니다.

## 공개 범위 주의

연구실 자료, 팀원 제공 원자료, 미공개 측정값은 공유 허가 여부를 확인한 뒤 게시합니다. API 토큰과 계정 비밀번호는 절대 Commit하지 않습니다.
