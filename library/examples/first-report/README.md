# 첫 보고서 수정 실습

[English](README.en.md) · [지원 환경](../../docs/support.md)

**원자료 → 오류 위치 → 보고서 사본 수정 → 재검산**을 한 번 수행한다. 모든 자료는 MIT 합성 예제이며 실제 연구·기관 자료가 없다. Python 3.10 이상과 텍스트 편집기면 실행할 수 있다. 아래 명령은 저장소 또는 ZIP을 푼 **루트 폴더**에서 실행한다. 새 `LAB_HOME`, `WORK_RESEARCH`, `WORK_ADMIN`은 실습용이며 이미 있는 작업 폴더를 재사용하지 않는다.

| 업무 | 원자료와 오류 | 수정 결과 |
|---|---|---|
| 연구표 | 적격 6건인데 revised 칸에 전체 8건의 `5/8`을 사용 | 해당 칸을 `3/6`으로 수정하고 복구 근거 두 건 대조 |
| 행정 점검 보고 | 전체 8행을 분모로 사용하고 공동 1위 한 곳 누락 | 유효 판정 `2/5 (40.00%)`, 공동 1위 해솔시·온빛시 |

필요한 업무 한 가지만 고른다. 분야 프로필은 연구 `research`, 행정 `administration`이다. 공통 요청·보고 규칙이 빠진 프로젝트에서만 `core`를 추가한다. 설치는 미리보기 후 `--apply`로 적용하며 전역 지침은 바꾸지 않는다. 계산만 해볼 때는 스킬 설치 단계를 생략해도 된다.

## 1. 연구표

원자료 [raw.json](research/raw.json)의 `rows`는 8건이다. 계획 [plan.json](research/plan.json)은 `alignment=accepted`인 6건에서 baseline과 revised를 비교한다. 원자료의 녹음 참조값은 합성 ID이며 음성 파일을 제공하지 않는다.

### 발급과 프로젝트 설치

```text
python -B -X utf8 scripts/research_export.py examples/first-report/research/raw.json examples/first-report/research/ko/draft.md WORK_RESEARCH --plan examples/first-report/research/plan.json
python -c "from pathlib import Path; Path('LAB_HOME').mkdir(exist_ok=True)"
python -B scripts/manage.py install --profile research --project WORK_RESEARCH --home LAB_HOME --runtime codex
python -B scripts/manage.py install --profile research --project WORK_RESEARCH --home LAB_HOME --runtime codex --apply
```

`WORK_RESEARCH/results.json`과 `report.md`에 같은 보고서 ID가 붙는다. 새 AI 대화에는 이 두 파일과 “연구계획의 집단으로 표를 검산하고 사본을 수정해 주세요”를 전달한다. 설치한 `minstar-research-review`는 비교 범위·근거·주장을 확인한다. 이 실습은 자동 스킬 선택을 시험하지 않는다.

### 진단·수정·재검산

```text
python -B -X utf8 scripts/research_claims.py audio WORK_RESEARCH/results.json WORK_RESEARCH/report.md
```

첫 실행은 종료값 **1**이다. JSON에서 `status=contradicted`인 행의 revised `checks`를 찾으면 기대 분자·분모가 `3/6`이다. `report.md`에서 **`5/8` 한 칸만 `3/6`으로 수정**한다. baseline `3/6`, 복구 `1/3`, 손상 `1/3`과 보고서 ID는 보존한다. 같은 명령을 다시 실행하면 모든 `claims[].status`가 `supported`, 종료값은 **0**이다. 두 방법의 정답률은 같다. 복구와 손상이 각각 한 건이므로 개선 효과를 단정하지 않는다.

### 두 근거 행

`WORK_RESEARCH/evidence.json`에 원자료에서 고른 분자 한 건과 분모에만 속한 한 건을 적는다. 아래 두 행은 복구율의 유효한 예다. 첫 행은 오답→정답, 둘째 행은 유보→유보다. 다른 적격 사례를 골라도 같은 조건이면 통과한다.

```json
[
  {"id":"study-01","recording_ref":"synthetic-01.wav","before_label":"other","after_label":"target"},
  {"id":"study-02","recording_ref":"synthetic-02.wav","before_label":"hold","after_label":"hold"}
]
```

```text
python -B -X utf8 scripts/research_claims.py audio WORK_RESEARCH/results.json WORK_RESEARCH/report.md --evidence WORK_RESEARCH/evidence.json --metric recovery
```

`evidence.matched=true`와 서로 다른 `role`인 `numerator`·`denominator_only`를 확인한다. 불확실 집단의 `study-07`을 대신 넣거나 전후 판정을 바꾸면 종료값 **1**이다. 연구계획과 다른 집단을 검산 옵션으로 덮어쓰면 입력 오류 **2**가 나온다. 원자료와 `results.json`은 수정하지 않는다.

## 2. 행정 점검 보고

원자료 [regions.csv](administration/regions.csv)·[inspections.csv](administration/inspections.csv)는 점검 8행이다. 기준 지역 밖 1행과 판정 없는 2행을 제외한 유효 판정은 5건이며 부적합은 2건이다.

### 사본과 프로젝트 설치

```text
python -c "from shutil import copytree; copytree('examples/first-report/administration','WORK_ADMIN')"
python -c "from pathlib import Path; Path('LAB_HOME').mkdir(exist_ok=True)"
python -B scripts/manage.py install --profile administration --project WORK_ADMIN --home LAB_HOME --runtime codex
python -B scripts/manage.py install --profile administration --project WORK_ADMIN --home LAB_HOME --runtime codex --apply
python -B -X utf8 scripts/data_report.py check WORK_ADMIN WORK_ADMIN/ko --lang ko --format brief
```

첫 종료값은 **1**이며 `report.aggregate`·`report.conclusion` 두 진단이 나온다. `WORK_ADMIN/ko/report.md`에서 첫 문장의 `8건 중 2건(25.00%)`을 **`5건 중 2건(40.00%)`**으로 고친다. 최고 부적합률 지역에 **해솔시·온빛시**를 적는다. 달샘시의 실제 0%와 가람시의 미산출 문장, 정상 `summary.csv`·`figure.svg`는 보존한다.

같은 명령으로 재검산하면 종료값 **0**이다. JSON으로 확인하려면 `--format brief`를 빼면 된다. 해솔시와 온빛시는 각각 `1/2`, 달샘시는 `0/1`, 가람시는 분모 0건이다. 전체는 지역 비율의 평균 대신 `2/5`로 다시 계산한다.

## 3. 재사용·실패 대응·제거

- **자기 자료:** 연구는 고유 `id`, `alignment`, 두 방법의 `labels`와 확정 계획을, 행정은 위 CSV 열·판정값을 맞춘다. 단위·집단이 다른 자료는 매핑과 계획을 먼저 검토한다. 이 검사기는 임의 문서 전체의 주장·인과를 검증하지 않는다.
- **다음 보고서:** 연구는 새 원자료·계획으로 새 출력 폴더에 발급한다. 이전 보고서 ID·근거 파일을 자동 재사용하지 않는다. 행정은 새 원표·보고서 경로로 같은 명령을 실행한다. 보고서 ID·계획 충돌이나 분모 오류가 계속 잡히는지 확인한다.
- **브라우저 CSV:** [로컬 검산 화면](../unit-audit/index.html)의 ‘설정 재사용’에서 열 연결을 내보낼 수 있다. 새 파일에서 명시적으로 가져오고 집단·지표를 확인한 뒤 새 보고값을 입력한다. 열 제목·순서가 달라지면 거부한다. 설정에는 원자료·이전 보고값이 없다. 이 화면은 현재 한국어 중심이며 위 CLI 실습은 두 언어로 제공한다.
- **종료값:** 0=지원 항목 일치, 1=수정·확인 필요, 2=입력·실행 오류. 오류 1은 프로그램 고장이 아니다. 파일명·지원 형식·계획·표 ID부터 확인한다. 이미 있는 출력 폴더는 덮어쓰지 말고 새 이름을 고른다.

```text
python -B scripts/manage.py status --project WORK_RESEARCH --home LAB_HOME --runtime codex
python -B scripts/manage.py uninstall --project WORK_RESEARCH --home LAB_HOME --runtime codex --skills minstar-research-review
python -B scripts/manage.py uninstall --project WORK_RESEARCH --home LAB_HOME --runtime codex --skills minstar-research-review --apply
```

행정 프로젝트는 대상 `WORK_ADMIN`, 스킬 `minstar-admin-report`로 바꾼다. 제거는 관리된 스킬 파일만 대상으로 하며 연구·보고서 사본은 남긴다. 갱신은 새 ZIP을 새 폴더에 풀고 같은 설치 명령에 `--update`를 추가해 미리 본다. 충돌한 개인 수정본은 보존·병합한다. [지원·유지관리 범위](../../docs/support.md)를 확인한다.
