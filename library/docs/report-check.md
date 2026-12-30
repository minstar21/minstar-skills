# 원자료와 보고서 검산

주력 작업은 원자료에서 분모·집단·판정·차트를 확인하고 **보고서 사본을 수정한 뒤 같은 명령으로 재검산하는 것**이다. [Python 표준 라이브러리](support.md)로 실행한다. 모델 인증·pip·스킬 설치는 필요 없다. AI는 필요한 검토 절차만 선택한다.

## 한 명령

반복 업무에서 명시 매핑과 같은 진단을 재사용할 때 선택한다. 산식과 자료가 충분한 작은 일회성 작업은 직접 검산해도 된다. 검사기 사용을 위해 별도 준비 보고서·해시 목록을 매번 작성하지 않는다. 필수 산출물은 요청한 수정 사본과 그 검증 결과다.

공개 ZIP을 한 번 풀고 **`library/`**에서 실행한다. [첫 검산과 다음 회차](../../README.md#첫-검산과-다음-회차)의 파일명과 경로를 참고한다. 아래 대문자 항목은 실제 경로로 바꾼다. REPORT.md와 DRAFT.md는 보고서 사본이다.

```text
python -B scripts/report_check.py table RAW.csv REPORT.md --mapping MAPPING.json --lang ko
python -B scripts/report_check.py research RAW.json DRAFT.md --plan PLAN.json --lang en
```

`table`은 연구·행정의 집단별 점검 비율 표에 사용한다(`admin`은 같은 명령의 별칭). `research`는 사례별 전후 판정 JSON에 사용한다. 자동으로 자료형·집단·방법 순서를 추측하지 않는다. 종료 0은 **제공한 범위의 지원 규칙과 일치**, 1은 수정·검토 필요, 2는 입력·계획·매핑 오류 또는 표 본문의 해석 미지원이다. 자유로운 연구 결론의 타당성이나 이용권 전체를 인증하지 않는다.

원자료·계획·보고서를 덮어쓰지 않는다. 변환·발급은 임시 폴더에서 검증 후 제거한다. 수정은 사용자가 만든 보고서 사본에서 한다. 중간 CSV를 영구 저장할 필요가 없다.

## 인계용 판정

0.3.44에서 담당자는 상세 검산 후 같은 파일로 `--format status`를 실행해 판정만 전달할 수 있습니다. START의 **인계용 판정만 출력**을 선택해도 됩니다.

```text
python -B scripts/report_check.py table RAW.csv REPORT.md --mapping MAPPING.json --format status
python -B scripts/report_check.py research RAW.json DRAFT.md --plan PLAN.json --format status
```

예시 출력은 `{"scope": "report-text", "status": "match", "exit_code": 0, "complete": true}`입니다. `complete`는 검산 범위에서 해석을 마쳤는지 나타냅니다. 모든 항목을 읽어도 수치가 틀리면 `true`와 종료 1이 함께 나옵니다.

| 결과 | 다음 업무 |
|---|---|
| 0 · `match` | 지원 항목 일치. 별도 표·그림, 원장 정의와 제출 요건은 담당자가 확인 |
| 1 · `calculation_error` 또는 `review_required` | 로컬에서 `--format brief`로 잘못된 값과 미확인 항목을 구분하고 사본 수정 |
| 2 · `unsupported` 또는 `invalid_input` | 미지원 문장은 직접 검토. 입력 오류는 열·방법·집단 이름과 매핑부터 점검 |

대소문자·유니코드·공백을 정리하면 같아지는 집단 표시명이나 연구 방법명은 원자료 담당자와 구분 기준을 정하세요. 원본을 보존하고 새 매핑의 표시명 또는 승인된 연구 사본과 계획을 함께 고치세요. 같은 목록에서 집단을 두 번 적어도 확인이 필요합니다.

판정 JSON 네 항목만 전달하세요. 원본 식별·위변조 검증에는 사용할 수 없습니다. 화면·명령줄·오류 로그는 보내지 마세요. 상세 출력과 `summary`에는 집단명, 사례 정보 또는 보고서 문구가 들어갈 수 있습니다. `status`와 `--on-match`는 함께 사용할 수 없습니다.

## 검사 성공 뒤 로컬 명령

첫 교정본과 다음 정상 보고서 모두 `--on-match COMMAND...`를 마지막 옵션으로 붙이면 검사 종료 0일 때만 지정한 로컬 argv를 실행한다. 예: `python -B scripts/report_check.py table RAW.csv READY.md --mapping MAPPING.json --format summary --on-match python COMPLETE.py`. 완료 명령은 호출자가 지정하며 보고서·매핑 내용에서 가져오지 않는다. 쉘 해석 없이 현재 작업 폴더·환경을 사용한다. 검사 오류·미지원·입력 오류는 실행을 막는다. 완료 명령 실패는 stderr에 별도로 표시하고 종료 2를 반환한다. 이 경우 JSON의 exit_code=0은 검산 결과이며 전체 명령의 성공을 뜻하지 않는다. stdout은 검산 결과 뒤 완료 명령 출력이 이어지므로 JSON만 필요한 호출은 이 옵션을 생략하거나 첫 JSON 행을 따로 읽는다.

여러 작업을 담은 완료 명령의 내부 중단은 작성자가 구성한다. 외부 파일 전송·실제 제출을 자동으로 추가하지 않는다. 이미 발생한 부작용을 되돌리거나 검사 후 자료 변경을 잠그는 기능은 없다. `check=True`로 직접 성공 분기를 만들어도 된다. 입력·보고서가 바뀌면 새로 검사한다.

## 자기 CSV 연결과 다음 회차 재사용

처음 연결할 때는 [자기 CSV 안내](../../docs/getting-started.md#내-csv-연결)를 따른다. 기존 매핑이 있고 보고서도 있으면 바로 `report_check.py table`을 실행한다. `inspect --mapping`은 보고서 없이 연결만 확인할 때 쓴다. 매핑 없는 `inspect`는 열 이름과 행 수를 확인하며 셀 값을 숨긴다. `--max-values 3`은 모든 열의 고유값을 열별 최대 3개, `--all-values`는 전부 출력한다. 두 옵션과 `--mapping`은 비공개 환경에서만 사용한다.

압축을 푼 **library/START.html → 직접 검산 → 자기 CSV 연결**에서 열·집단·판정을 지정하거나 아래 명령을 사용합니다. 자료의 업무 규칙을 먼저 확인하세요. `group`은 지역·연구기관·업무관 등 보고 집단이며, `fail`은 보고할 오류·부적합 건수입니다.

```text
python -B scripts/csv_setup.py prepare RAW.csv --report REPORT.md --id ID --group Branch --status Decision --pass ok --fail bad --missing wait --groups A B --output mapping.json --lang ko
```
의미가 빠졌을 때만 inspect, 매핑만 만들 때는 create를 쓴다. 교정 후에는 저장 매핑으로 report_check를 재사용하며 최종 성공 작업은 종료 0을 확인한 뒤 실행한다.


열 이름과 값은 실제 CSV로 바꿉니다. `--groups`에는 보고할 모든 집단을 적고 현재 행이 없는 집단도 포함합니다. 부분 집단은 `--where COLUMN=VALUE`, 빈 판정을 제외하려면 `--blank-is-missing`을 명시합니다. 매핑은 새 파일에 저장하며 기존 파일은 덮어쓰지 않습니다. 다음 회차에는 같은 매핑으로 새 자료를 검증합니다. 필수 열이 없거나 선택된 행에 모르는 집단·판정이 있으면 중단합니다. 필터에서 빠진 행의 새 집단, 같은 이름으로 바뀐 판정 의미는 직접 확인하세요. 기준 변경 시 기존 매핑을 보존하고 새 파일명으로 연결합니다. 표시 이름을 바꾸려면 매핑의 `regions` 아래 `ko`·`en`을 수정합니다.

이전과 현재 매핑 파일을 별도로 받았으면 두 규칙을 비교하고 현재 CSV의 연결을 확인합니다.

```text
python -B scripts/csv_setup.py inspect NEW.csv --mapping CURRENT.json --previous-mapping PREVIOUS.json
```

종료 0과 `same_rules`는 파일에 기록된 규칙이 같고 현재 CSV가 매핑 검증을 통과했다는 뜻입니다. 검증을 통과하면 `rows`에 입력(`input`)·선택(`selected`)·제외(`excluded`) 행 수가 표시됩니다. 규칙이 같아도 입력 행이 모두 제외되면 종료 2와 `no_selected_rows`를 반환하므로 이번 회차의 범위와 필터를 확인하세요. 머리글만 있는 CSV는 세 행 수가 0이고 같은 규칙이면 `same_rules`를 반환합니다.

규칙이 바뀌면 종료 2와 `changed`를 반환하고 `changes`에 `columns`, `regions`, `statuses`, `encoding`, `delimiter`, `where` 중 바뀐 항목만 담습니다. 매핑이나 CSV 오류는 `invalid_previous_mapping`, `invalid_current_mapping`, `invalid_source`로 표시합니다. 집단 코드 기본값과 인코딩·구분자 기본값은 실제 적용값으로 비교합니다. 허용값의 순서와 중복은 무시하지만, 코드를 생략한 집단은 항목 순서가 기본 코드를 바꿀 수 있습니다. 판정이나 범위의 업무 의미가 같은 이름으로 바뀌었는지는 자료 담당자와 확인하세요.

지원하는 수치·순위·0건·미산출 문장이 맞으면 두 문단도 그대로 보존합니다. **계산 오류**는 근거와 다른 수치·결론, **해석 미지원**은 검사기가 읽지 못한 문장입니다. 미지원 문장을 오답으로 고치지 말고 원자료로 검토하세요. JSON의 두 진단 목록을 각각 확인합니다. 종료값은 `0=지원 범위 일치`, `1=계산·결론 오류`, `2=미지원 또는 입력 오류`이며, 두 진단이 함께 있으면 1입니다. 본문 한 파일은 표·차트를 검사하지 않습니다.

`report_check table --format json`은 본문·번들 모두 객체를 반환합니다. 이전 native 번들의 배열 출력을 읽던 코드는 `errors` 필드를 사용하도록 바꿉니다. 원시 `data_report.py`의 기존 배열 API는 유지합니다. `status`, `calculation_errors`, `unsupported`, `complete`를 함께 읽고, `complete`는 해석 미지원 항목 유무만 뜻합니다. `unsupported[].clause`는 공백을 정리한 뒤 나눈 구절의 1부터 시작하는 번호이며 원본 줄 번호가 아닙니다. 지원 문법의 필수 전체·최고·0건·미산출 주장 누락도 `missing`으로 표시합니다.

[새 한영 CSV 두 회차 실습](../examples/csv-reuse/README.md)에서 매핑 준비·수정·재사용·정상 본문 보존을 확인할 수 있습니다.

## 자기 CSV 연결

프로젝트에 매핑 JSON 하나를 둔다. 열·판정·집단은 원자료 규칙을 확인해 명시한다.

```json
{
  "columns": {"id": "ID", "region": "Branch", "status": "Decision"},
  "regions": {
    "A": {"ko": "동부", "en": "East", "code": "r1"},
    "B": {"ko": "서부", "en": "West", "code": "r2"}
  },
  "statuses": {"bad": "fail", "ok": "pass", "wait": ""},
  "where": {"Branch": ["A", "B"]},
  "encoding": "utf-8-sig",
  "delimiter": ","
}
```

- `where`는 열별 허용 문자열 목록의 AND 조건이다. 생략하면 전체 행을 선택한다. 선택·제외 행 수를 출력하고, 선택된 행의 모르는 집단·판정을 거부한다. 제외한 행도 열 너비는 검사한다.
- 집단 코드는 생략하면 매핑 순서대로 `r1`, `r2`가 된다. 기존 보고서 코드가 있으면 `code`로 보존한다. 중복·빈 코드는 거부한다.
- 같은 ID의 선택값이 같은 반복 행은 선택 행 수에 포함하고 집계에서는 한 건으로 센다. 값이 다르면 중단한다. 결측 판정은 빈 문자열로 명시하며 유효 분모에서 제외한다.
- 인코딩은 UTF-8/BOM 또는 CP949, 구분자는 comma/TAB/semicolon을 명시할 수 있다. 값을 자동 정리하거나 열 이름을 추정하지 않는다.
- 두 번째 자료에도 같은 매핑을 **다시 검증**한다. 열 의미·상태·범위가 바뀌면 새 매핑을 만든다. 기관 자료가 담긴 매핑을 공통 스킬이나 GitHub 예제에 복사하지 않는다.

보고문만 주면 본문만 검사하며 `charts_checked=false`, `summary_checked=false`다. `REPORT.md` 대신 `summary.csv`, `figure.svg`, `report.md`가 있는 폴더를 주면 기존 집계표·차트 검사도 실행한다. native `regions.csv`+`inspections.csv` 폴더도 지원하며 이 경로는 기준표의 지역만 집계하는 기존 계약을 유지한다.

## 바로 해보기

두 회차의 명령은 모두 `library/`에서 실행한다. 스키마가 명확하면 헤더·부분 행 미리보기 없이 `csv_setup.py prepare RAW.csv --report DRAFT.md`에 기존 create 옵션과 --lang을 지정한다. 원자료 검증·새 매핑 저장이 실패하면 검사기를 호출하지 않고 종료 2로 끝난다. 성공한 매핑은 보고문 오류(1)·미지원(2)에도 보존되므로 이후에는 report_check로 재사용한다. 기존 출력은 교체하지 않는다. 매핑만 만들 때는 create를 유지한다.

### 최종 검증 요약

JSON·summary의 `facts`는 명시 매핑·집단·중복 ID 규칙으로 집계한 원자료 값이다. `valid`는 유효 분모, `failed`는 분자, `rate`는 % 없는 백분율 문자열(미산출 null), `highest`는 공동 최고 목록이다. `groups`는 집단별 code·name·valid·failed·rate 목록이다. 원자료의 범위·총계·한 집단을 대조한 뒤 교정·제출 기록에 재사용한다. 전체 집단표를 별도로 재작성할 필요는 없으며 요청된 독립 계산이나 불일치는 해당 범위에서 확인한다.

표 검사 JSON·summary에서 `review_checked_scope`는 지원 항목이 일치했으므로 `scope`, `summary_checked`, `charts_checked`를 확인하고 필요한 별도 검토와 제출 요건을 판단할 차례임을 뜻한다. 이전 `submit_checked_report` 값을 확인하던 JSON 소비 코드는 `review_checked_scope`로 변경한다. `correct_flagged_errors`는 확인된 오류 교정, `review_unsupported_clauses`는 미지원 내용의 원자료 검토를 안내하며 혼합이면 두 작업을 표시한다. `complete`는 지원 범위에서 해석을 마쳤는지 나타내므로 계산 오류가 있어도 `true`일 수 있다.

의미 부족·입력 연결 실패는 추가 확인하고 보고문 오류는 고친다. 회차별 한 번의 원자료 대조에서 총계·한 집단·요청된 사례를 함께 확인하고 근거도 한 번에 기록한다. 다음 자료는 같은 의미의 매핑을 유지하고 새 입력을 검산한다. 원자료 대조·교정과 최종 `subprocess.run(command, check=True)`를 한 프로세스로 묶고 그 성공 분기 안에서 근거·요청된 로컬 완료 기록·마커까지 처리한다. 완료 기록만의 별도 호출은 생략한다. 셸 줄바꿈·세미콜론은 실패 중단을 보장하지 않는다. 수정 진단은 brief/json, 제출에는 summary를 선택하며 형식만 바꾼 재검사는 생략한다.

```text
python -B scripts/report_check.py table RAW.csv REPORT_FOLDER --mapping mapping.json --lang ko --format summary
```

요약에는 검사 범위와 종료 상태, 집단별 집계(`facts`), 미지원 구절 또는 누락 항목(`unsupported`), 입력 식별용 `fingerprint`가 들어간다. 매핑된 원자료는 입력·선택·제외·고유 ID 수도 표시한다. 집단명과 본문 구절 등 상세 정보가 포함될 수 있어 이 요약은 로컬 검증 기록에 두고 판정만 인계할 때는 `--format status`를 사용한다. 연구 JSON의 상세 출력은 brief/json을 사용한다.

fingerprint는 입력 파일·매핑·보고서의 SHA-256들과 언어를 정렬한 JSON의 SHA-256이다. 원자료가 폴더면 regions.csv/inspections.csv, 보고서가 폴더면 세 파일을 포함한다. 계산 전후 값이 달라지면 종료 2로 요약 발급을 중단한다. 동일성 표식이며 과학적 타당성·파일의 출처 신뢰도는 별도로 검토한다. 이 요약의 크기가 모든 출력보다 작다고 보장하지 않으며, 상세 기록을 반복 붙이던 제출에서 선택적으로 사용한다.

English: use `table ... --format summary` for a local verification record. It includes group names, aggregated figures, unsupported report clauses when found, and a content/language fingerprint. Use `--format status` for a decision-only handoff. `complete` means supported interpretation finished and can be true alongside calculation errors. After a match, `next_action` is `review_checked_scope`. Update JSON consumers that looked for `submit_checked_report`. Review the checked scope and any separate submission requirements. Different before/after fingerprints return 2 without a success receipt.

### 한영 실습

[작은 합성 CSV와 한영 초안](../examples/mapped-inspections/README.md)에서 잘못된 분모를 고친다. 정상 집단 결론과 원본을 보존하고 같은 명령으로 다시 확인한다. 기존 [연구표 실습](../examples/first-report/README.md#1-연구표)은 아래처럼 발급·검산을 한 번에 실행할 수 있다.

```text
python -B scripts/report_check.py research examples/first-report/research/raw.json examples/first-report/research/en/draft.md --plan examples/first-report/research/plan.json --lang en
```

이미 발급한 `results.json`과 ID가 붙은 `report.md`도 지원한다. 다른 계획을 지정하거나 보고서 ID가 다르면 중단한다. 임의 표 머리글·새 집단 정의·근거 행 제출 등 고급 옵션은 기존 `research_claims.py`를 사용한다. 이 명령이 해당 옵션까지 자동 추론하지 않는다.

## START 입력 확인 / Verify preview inputs

`report_check.py table RAW.csv COPY.md --mapping RULES.json --preview-sha256 CSV_SHA256 MAPPING_SHA256`는 화면에서 고른 원장과 매핑 바이트를 확인합니다. 파일 불일치는 종료 2입니다. 매핑 때문에 모든 데이터 행이 제외되면 화면과 CLI에서 검산을 중단합니다. 머리글만 있는 원장과 선택 행에 유효 판정이 없는 회차는 검산할 수 있습니다. 인계용 `--format status`는 기존 네 필드만 출력합니다. 상세 오류와 복구 안내는 로컬 summary 또는 brief로 확인하세요. 전체 분모·분자에는 `1,234`처럼 올바른 천 단위 표기를 쓸 수 있습니다. 수치가 다른 문장은 로컬 summary/json의 `aggregate_clauses`에 정규화된 구절 번호·본문과 기대 수치가 나타납니다.

The optional pair of digests checks the exact bytes for the records and mapping. The report copy can be corrected between runs. A mismatch exits 2. When a mapping excludes every data row, both START and the CLI stop the check. Header-only inputs and selected records with no valid outcomes can still be checked. Aggregate counts accept standard thousands grouping such as `1,234`. Status-only output keeps its four fields. Local summary/json includes `aggregate_clauses` for supported aggregate mismatches, with one-based normalized clause positions, text and expected counts.

### 로컬 회귀 기록 / Local regression record

Windows에서 `python -X utf8 -B tools/test_integrity.py`를 저장소 루트에서 실행합니다. 동봉된 한글·영문 합성 예제에서 첫 회차의 잘못된 분모를 사본에서 교정하고 같은 명령으로 일치를 확인했습니다. 둘째 회차는 기존 매핑을 재사용하고 정상 본문을 보존했습니다.

The optional browser regression uses an environment with Playwright, Chrome and PowerShell 7. From the repository root run `python -X utf8 -B tools/test_browser_preview.py`. It opens the local START page at 360 px in Korean and English, downloads a new mapping, loads a saved one, and runs the displayed command in PowerShell. It checks file swaps, unavailable rates, excluded rows and recovery. Browser automation measures application behavior. Human task completion time is unmeasured.

## Handoff

In 0.3.44, select **Status only for handoff** or use `--format status` with table or research. Share just the four JSON fields (scope, status, exit_code, complete) where permitted. No input identity or signature is included. Keep command history, paths, detailed output, mappings and logs private. Status mode excludes `--on-match`. Use `brief` locally for corrections. A complete check can still find errors. Require exit 0 and `match` for supported claims. Resolve missing or unparsed claims separately. Choose distinct group labels and method names after case, whitespace and Unicode normalization. Keep source files intact.

CSV inspection hides cell values by default. Explicit `--max-values N` or `--all-values` exposes values from every column. Saved mappings can include private labels and filter values.

To compare rules before reuse, run `csv_setup.py inspect NEW.csv --mapping CURRENT.json --previous-mapping PREVIOUS.json`. Exit 0 (`same_rules`) means the saved rules compare equal and the current CSV passes mapping validation. After validation, `rows` shows input, selected, and excluded row counts. When the rules match but filters exclude every input row, `no_selected_rows` returns exit 2. Review the filters and batch scope. A header-only CSV shows three zero counts and returns `same_rules` when the rules match. Changed rules return exit 2 and list the changed categories. When region codes are implicit, changing region order can change the assigned codes. Confirm any changes in the business meaning of unchanged labels with the source owner.

## English

From `library/`, see the [two-batch commands](../../README.en.md#first-correction-and-reuse). Use `python -B scripts/report_check.py table RAW.csv REPORT.md --mapping MAPPING.json --lang en`, or `research RAW.json DRAFT.md --plan PLAN.json --lang en` for paired-label JSON. Inspect the scope, fix a report copy, and rerun the same command. Exit 0 means the supported checks match. Exit 1 requires correction or review. Exit 2 indicates invalid input or unsupported report text. A report text file covers the text only. A native report folder checks the text, summary table and chart. Mapping records the source columns, labels, statuses, filters, encoding and delimiter. Missing required headers and unknown selected values stop the check. Reconfirm definitions and exclusions and save a new mapping when the criteria change. Read unsupported claims against the source. The checker reads CSV records and aggregates selected IDs in memory. See the [bilingual example](../examples/mapped-inspections/README.md).
