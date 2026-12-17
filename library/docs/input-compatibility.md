# 자기 자료의 첫 점검

원자료를 읽기 전용으로 확인한다. 설치·모델 인증·CSV 변환은 필요 없다. 저장소 또는 ZIP의 루트에서 실행한다.

```text
python -B scripts/check_input.py examples/first-report/research/raw.json
python -B scripts/check_input.py examples/first-report/research/raw.json --plan examples/first-report/research/plan.json
python -B scripts/check_input.py examples/data-report
```

`--lang` 기본값은 `ko`이며 영문 보고서에는 `--lang en`을 지정한다. JSON 상태 키는 두 언어에서 동일하다.

첫 명령은 `needs_plan`과 종료 2, 다음 두 명령은 `ready`와 종료 0을 반환한다. `commands`는 다음 명령의 인자 배열이다. `DRAFT.md`, `REPORT.md`, `REPORT_BUNDLE`, `NEW_FOLDER`를 실제 작업 경로로 바꿔 실행한다. 도구는 명령을 대신 실행하거나 파일을 만들지 않는다.

| 상태 | 의미 | 다음 작업 |
|---|---|---|
| ready | 현재 자료와 선택 조건이 지원 산식에 맞음 | 표시된 명령으로 보고서 사본을 실제 검산 |
| needs_plan | 쌍별 JSON을 발견했지만 방법 순서·집단을 정할 계획이 없음 | 연구계획의 report_id·before·after·cohort를 별도 JSON으로 제공 |
| unsupported | 지원 입력 형식을 찾지 못함 | 원자료 구조와 검사 산식의 명시적 매핑을 만들고 표본 대조 |
| invalid | JSON·필수 열·계수·선택 계획 등이 잘못됨 | 출력한 위치·이유를 원자료 담당자와 확인 |

`report_checked`는 항상 false다. `ready`도 보고서의 결론·차트·근거·인과관계를 확인한 상태는 아니다. 실제 검산은 후속 명령의 결과로 판단한다. 분모가 없으면 0으로 대체하지 않는다. 방법 순서와 집단은 자료 이름이나 배열 순서에서 추정하지 않는다.

입력 텍스트는 UTF-8(BOM 허용)을 사용한다. 지원 입력은 `regions.csv`+`inspections.csv`, 문서 검수 원장의 `direct_full_text_panel`, 사례별 `rows[].labels` 쌍별 연구 JSON이다. 기존 검사기의 실제 스키마 검증 함수를 재사용한다. 쌍별 자료는 계획을 제공한 뒤 선택 방법·집단과 요약 계수를 검증한다. CSV 열 자동 추정, 임의 PDF/슬라이드 읽기, 자유로운 연구 설계의 타당성은 포함하지 않는다.

## English

Run `python -B scripts/check_input.py SOURCE [--plan PLAN.json] --lang en` from the extracted root. It reads local files without changing them and returns structured compatibility diagnostics and suggested argument arrays. Replace uppercase path placeholders before executing a suggested command. `ready` means input compatibility; `report_checked` remains false. `needs_plan`, `unsupported` and `invalid` exit with code 2. Supply study-defined method order, cohort and report ID; the tool does not infer them. Supported inputs are inspection CSV pairs, the native sample-review ledger, and paired-label research JSON. Report correctness and unsupported prose still require the subsequent checker or a source-based review.
