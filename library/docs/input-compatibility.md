# 자기 자료의 첫 점검

원자료를 읽기 전용으로 확인한다. 설치·모델 인증·CSV 변환은 필요 없다. 공개 ZIP을 한 번 풀고 **`library/`에서 실행**한다. 원장 한 파일의 CSV는 [열과 판정 연결](../../docs/getting-started.md#내-csv-연결)로 바로 간다.

## 연구 JSON과 보고서 사본

사례별 `rows[].labels`에 두 방법의 판정이 있으면 연구계획에서 `before`, `after`, `cohort`, `report_id`를 확인한다. [합성 계획](../examples/first-report/research/plan.json)과 [원자료](../examples/first-report/research/raw.json)의 구조를 참고한다. 아래 경로는 실제 파일로 바꾸고 보고서는 **새 사본**을 지정한다.

```text
python -X utf8 -B scripts/report_check.py research work/raw.json work/draft.md --plan work/plan.json --lang ko
```

[연구표 예시](../examples/first-report/README.md#1-연구표)의 적격 사례는 6건이다. 전체 8건의 `5/8`을 적격 집단에 썼다면 `revised` 열만 `3/6`으로 고쳐 같은 명령을 다시 실행한다. 이미 발급한 결과는 내장 계획과 보고서 ID를 확인한다. 새 회차는 방법 순서·대상·해당 보고서 ID를 다시 확인한다.

## 형식이 불분명한 경우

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

## 지원 밖의 자료

| 입력 | 확인할 수 있는 부분 | 직접 확인할 부분 |
|---|---|---|
| 집단별 판정 CSV와 자유 문장 | 매핑으로 지원 비율·순위·미산출 확인 | `unsupported` 구절의 기간·대상과 분자·분모를 원장으로 대조 |
| 검수 표본 원장 | `ledger` 명령으로 지원하는 표본 검수율 확인 | 전체 진척률은 별도 모집단 건수와 완료 건수로 검산 |
| PDF·슬라이드, 다른 JSON | 대응하는 원자료와 지원 문장이 있으면 그 부분만 사본에서 검산 | 원본 화면의 셀·축·주석과 추출 결과를 대조하고, 연구 설계·인과 해석은 별도 검토 |

## English

For a raw CSV use the [mapping guide](../../docs/getting-started.en.md#your-csv). For paired `rows[].labels`, confirm method order, cohort and report ID with the [plan](../examples/first-report/research/plan.json). Run from `library/` with your own report copy:

```text
python -X utf8 -B scripts/report_check.py research work/raw.json work/draft.md --plan work/plan.json --lang en
```

Recheck the same copy after correcting a confirmed error. For the next study, reconfirm the methods, cohort and report ID. For other JSON shapes or unsupported prose, compare each claim with the source rows. Sample review rates need separate population totals to establish overall progress. Review original PDF or slide labels and any causal claims separately.

Run `python -B scripts/check_input.py SOURCE [--plan PLAN.json] --lang en` from `library/` after extracting once. It reads local files without changing them and returns structured compatibility diagnostics and suggested argument arrays. Replace uppercase path placeholders before executing a suggested command. `ready` means input compatibility; `report_checked` remains false. `needs_plan`, `unsupported` and `invalid` exit with code 2. Supply study-defined method order, cohort and report ID; the tool does not infer them. Supported inputs are inspection CSV pairs, the native sample-review ledger, and paired-label research JSON. Report correctness and unsupported prose still require the subsequent checker or a source-based review.
