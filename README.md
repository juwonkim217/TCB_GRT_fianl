# TCB–GRT 교육용 Research Lab v4.0

**Educational Thermocompression Bonding (TCB) + Gate Resistance Thermometry (GRT) Digital Twin for GaN-on-Si CMOS Integration**

TCB 본딩 헤드, 시편 가열, 접촉 기반 하중, 냉각, GRT 프로브와 온도 Calibration을 시각적으로 설명하는 교육용 시뮬레이터입니다.

## 실행 / Launch

- **[v4.0 시뮬레이터 HTML 다운로드](./TCB_GRT_Final_v4.0.html)** — Chrome 또는 Edge에서 열면 됩니다. 별도 설치 불필요
- **웹 실행 주소(배포 후)**: https://juwonkim217.github.io/TCB_GRT_fianl/
- GitHub Pages 활성화 전에는 위 웹 주소가 작동하지 않을 수 있습니다. 저장소의 `Settings → Pages → Deploy from a branch → main → /(root) → Save` 설정이 필요합니다.
- `index.html`은 최종 시뮬레이터로 자동 이동하는 시작 페이지입니다. 원본 `TCB_GRT_Final_v4.0.html`과 함께 유지하세요.
- HTML에는 Plotly/CAD 메쉬가 내장되어 있습니다. WebGL이 어려우면 2D 대체 화면이 표시됩니다.

## 주요 기능

- 본딩 팁 접촉 이전 하중 0 N, 접촉 후 등가 강성에 따른 하중 상승, 유효 접촉 압력 표시
- 히터 및 시편 온도 분리, 공정 이력 그래프/CSV, 냉각 및 GRT 프로브 접근 인터록
- **FEA 27개 사전 계산 조건(온도 × 하중 × 시간)** 조회, 변수별 비교, Warpage peak-to-valley / 평균 von Mises 응력 표시; 새 FEA 해석이나 보간은 하지 않음
- **GRT Thermal Lab**: 50→75→100→125°C 가상 Calibration 가열·안정화·저항 샘플, Power sweep, 유효 열저항 계산
- **GRT Regression Lab**: A/B 소자 각각의 `T,Rg`, `P,Rg` 데이터 붙여넣기, OLS 기울기·R²·열저항·비교 그래프·CSV 출력. 합성 예제 데이터는 실측이 아님
- 회귀 계수 보정 선택(곱하기 / 나누기 / 미적용). `W/(W+38 µm)` 보정은 아직 검증되지 않은 가정

## 권장 시연 절차

1. `T = 300°C`, `F = 30 N`, `t_b = 5 s`, 유효 접촉면적 `A = 100 mm²` 입력
2. 공정 실행 → 예열, 접촉, 가압, 유지, 냉각, 헤드 상승, 프로브 접근을 확인
3. 공정 CSV 다운로드, FEA 하중 10/30/50 N 조건 비교
4. GRT Thermal Lab의 Calibration → Power sweep → 열저항 추출
5. Regression Lab에서 제공된 **합성 예제** 또는 사용 권한을 확인한 데이터로 분석 후 결과 CSV 출력

## Repository 파일 구성 (현재 실제 경로)

| 파일 | 내용 |
| --- | --- |
| [`index.html`](./index.html) | GitHub Pages 시작 페이지 |
| [`TCB_GRT_Final_v4.0.html`](./TCB_GRT_Final_v4.0.html) | 통합 HTML 시뮬레이터 |
| [`TCB_GRT_3D_CAD_Assembly.step`](./TCB_GRT_3D_CAD_Assembly.step) | 실제 CAD STEP 형상 |
| [`preview_regression.png`](./preview_regression.png) | GRT 회귀분석 화면 |
| [`analysis/3D_FEA_27_cases.csv`](./analysis/3D_FEA_27_cases.csv) | 기존 27개 FEA 결과 |
| [`validation/test_v4.py`](./validation/test_v4.py) | Playwright/Chromium 자동 테스트 |
| [`validation/test_results_v4.json`](./validation/test_results_v4.json) | 23개 과거 자동 점검 결과 |
| [`CHANGELOG.md`](./CHANGELOG.md) | v3.0 → v4.0 개선 기록 |
| [`CONTRIBUTING.md`](./CONTRIBUTING.md) | 팀원 협업, Issue/PR 안내 |

## GitHub Actions 자동 검증

- [자동 시험 실행 기록](./actions/workflows/validate.yml) — `.github/workflows/validate.yml`을 이용해 `main`에 Push하거나 Pull Request를 만들 때 Playwright/Chromium 테스트를 자동 실행합니다.
- [GitHub Actions 실행 화면](https://github.com/juwonkim217/TCB_GRT_fianl/actions)에서 초록색 체크 표시를 확인하세요.
- 자동 시험은 WebGL 비활성인 **교육용 기능 검증**이며, 실사용자 브라우저의 3D 형상 표시와 충돌 검증은 별도로 필요합니다.
- 실행이 끝나면 해당 작업의 `Artifacts`에서 시험 JSON 및 캡처 이미지를 확인할 수 있습니다.
- 팀원 협업 방식은 [CONTRIBUTING.md](./CONTRIBUTING.md)를 참고하세요.

## 검증 및 재현성

`validation/test_v4.py`는 Playwright 및 Chromium 환경에서 실행했던 스크립트입니다. 기존 결과는 **23개 PASS**였으나 WebGL이 비활성화되어 있었고, 실제 CAD 충돌, 3D 렌더링, 장비 성능 또는 실측 GRT를 인증하지 않습니다. 스크립트의 Chromium 경로는 `/usr/bin/chromium`이므로 Windows에서는 로컬 환경에 맞게 수정해야 할 수 있습니다.

## 중요: 모델과 실측의 구분

- 장비 및 온도 모델은 **교육용 가상 시뮬레이션**입니다. 히터/로드셀/정밀 계측기를 실제 구동하지 않습니다.
- 내부 GRT Calibration 및 Power-sweep 샘플은 **다른 HEMT 데이터에서 얻은 회귀계수로 생성한 synthetic 데이터**입니다. 이 장비에서 본딩된 소자의 측정이 아닙니다.
- `Rth,eff ≈ (dRg/dP)/(dRg/dT)`는 동일한 저항 보정과 선형성 등을 전제하며, 최고 채널 온도의 직접 측정은 아닙니다.
- FEA는 단순 bilayer 시편의 기존 결과입니다. 실제 접촉층, 기구 전체의 열·구조 연성, 메쉬 수렴 검증 및 잔류 warpage는 포함하지 않습니다.
- 40°C 프로브 접근, 400°C 과온 주입 및 동적 가열/냉각 시간은 **교육용 가정**으로 실제 안전 레시피가 아닙니다.
- 공유 전에 팀원과 연구실 자료의 공개 권한을 확인하세요.

## 영상 및 팀 프로젝트

완성된 시연 영상의 공유 URL을 확정하면 여기에 연결할 수 있습니다.

공동작업자는 `Settings → Collaborators and teams` 또는 `Settings → Collaborators`에서 초대할 수 있습니다. 협업 방식은 [CONTRIBUTING.md](./CONTRIBUTING.md)에서 확인하세요.
