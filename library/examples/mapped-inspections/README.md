# 첫 실습: CSV 보고서의 분모 수정 / First walkthrough

[프로젝트 안내](../../README.md) · [지원 환경](../../docs/support.md)

## 목표와 원자료

처음 쓰는 연구자·행정 실무자가 **원자료를 보존하면서 잘못된 분모 한 곳만 고치고 재검산**하는 실습이다. 실제 기관 자료는 포함하지 않는다. Python 표준 라이브러리만 사용한다. 저장소 또는 배포 ZIP을 한 번 풀고 루트에서 실행한다. Windows Python 3.12.12가 확인된 실행 환경이며 다른 버전은 [지원 범위](../../docs/support.md)를 확인한다.

| 파일 | 역할 |
|---|---|
| `raw.csv` | 사례 ID·지역·판정의 합성 원자료 |
| `mapping.json` | A–D만 선택, Pilot 제외, ok/pass·bad/fail·wait/유효 판정 없음의 명시적 연결 |
| `draft.ko.md` / `draft.en.md` | 분모 오류 한 곳을 포함한 한영 초안 |

원자료 → 범위·중복·판정 확인 → 보고서 사본 진단 → 오류 한 곳 수정 → 같은 명령으로 재검산.

## 1. 사본 준비와 원자료 확인

아래 명령은 `FIRST_WORK`가 이미 있으면 중단한다. 기존 폴더나 원본을 덮어쓰지 않는다. 영문 실습은 첫 명령의 `draft.ko.md`를 `draft.en.md`로 바꾸고 아래 검산의 `--lang ko`를 `--lang en`으로 바꾼다. 같은 폴더에서 두 언어를 연속 실행하려면 첫 실습을 보관하고 새 폴더 이름을 사용한다.

```text
python -c "from pathlib import Path; p=Path('FIRST_WORK'); p.mkdir(); (p/'report.md').write_bytes(Path('examples/mapped-inspections/draft.ko.md').read_bytes())"
python -B scripts/csv_setup.py inspect examples/mapped-inspections/raw.csv --mapping examples/mapped-inspections/mapping.json
```

이 실습은 연결 규칙을 미리 제공한다. 실제 자기 CSV에는 그대로 재사용하지 않는다. 원본 CSV·매핑·초안을 직접 열어 범위를 확인한다.

## 2. AI와 작업할 때만 분석 스킬 설치

모델 없이 명령을 따라가는 경우에는 이 절을 생략한다. 첫 명령은 미리보기, 둘째만 설치다. 필요한 스킬은 `minstar-data-analysis` 하나다. 설치 출력의 `read_after_install`을 현재 AI 대화에서 읽히고 아래 요청을 전달한다. 기존 전역 스킬을 재사용하면 출력이 가리키는 실제 경로를 확인하며 홈 전체를 탐색하지 않는다.

```text
python -B scripts/manage.py install --skills minstar-data-analysis --runtime codex --project FIRST_WORK
python -B scripts/manage.py install --skills minstar-data-analysis --runtime codex --project FIRST_WORK --apply
```

Gemini는 `--runtime gemini`, Claude는 `--runtime claude`로 바꾼다. 파일 배치와 본문 읽기 경로를 제공하며 실제 Gemini·Claude 모델 실행은 미측정이다.

> 설치 출력의 read_after_install 본문을 읽으세요. 허용 범위는 FIRST_WORK와 examples/mapped-inspections의 원자료·매핑·초안, scripts/report_check.py의 로컬 실행입니다. 다른 프로젝트와 홈은 탐색하지 마세요. CSV의 범위·중복·판정을 독립 집계한 뒤 report.md의 잘못된 분모만 수정하세요. 원본과 정상 문장은 보존하세요. 같은 검산 명령으로 수정본을 확인하고 변경한 문장과 근거를 짧게 보고하세요. 설치·계산 외 모델 CLI나 Actions는 실행하지 마세요.

## 3. 첫 진단과 수정

```text
python -B scripts/report_check.py table examples/mapped-inspections/raw.csv FIRST_WORK/report.md --mapping examples/mapped-inspections/mapping.json --lang ko
```

첫 결과는 **종료 1**이다. 분모 7·28.57%가 잘못됐다는 진단을 확인한다. 편집기로 사본 첫 문장의 `7건 중 2건(28.57%)`만 `5건 중 2건(40.00%)`으로 고친다. 영어는 `2 of 7 valid inspections (28.57%)`를 `2 of 5 valid inspections (40.00%)`로 고친다. 다른 문장은 그대로 둔다.

| 원자료 처리 | 건수 |
|---|---:|
| 입력 행 | 8 |
| Pilot 제외 후 선택 행 | 7 |
| 같은 ID의 동일 반복을 한 건으로 센 사례 | 6 |
| 유효 판정 | 5 |
| 부적합 | 2 |

대기 1건은 유효 판정에서 제외된다. 따라서 전체 부적합률은 2/5=40%다. 지역별 동부·서부 공동 최고 50%, 남부 0%, 대기 미산출은 수정하지 않는다.

## 4. 재검산과 완료

3절의 **같은 명령**을 다시 실행한다. 종료 0이면 지원하는 본문 계산 검사를 통과한 것이다. 원자료·매핑·초안은 그대로이고 사본 한 문장만 바뀌었는지 diff로 확인한다. 종료 1은 계산 불일치, 종료 2는 입력·실행 문제 또는 해석 미지원일 수 있으므로 출력의 진단을 읽는다. 단일 본문 성공으로 표·차트나 임의 문장의 의미까지 검사했다고 보고하지 않는다.

**완료 산출물:** `FIRST_WORK/report.md`, 전후 진단, 변경 문장과 분모 근거. 설치한 경우에는 같은 프로젝트의 선택 스킬만 미리보기 후 제거할 수 있다.

```text
python -B scripts/manage.py uninstall --skills minstar-data-analysis --runtime codex --project FIRST_WORK
```

제거도 확인 후 `--apply`를 붙인다. 보고서 사본·원자료는 지우지 않는다. 자기 CSV는 [열·판정·범위 연결](../../docs/report-check.md)과 [두 회차 재사용 실습](../csv-reuse/README.md)을 따른다. 이 실습 결과는 기능 확인이며 사람의 시간·이해도 개선 측정은 아니다.

## English walkthrough

Run the same numbered steps from the repository or extracted ZIP root. Use `draft.en.md` in step 1 and `--lang en` for both checks. `FIRST_WORK` must be new. Sources and the prepared mapping stay unchanged; do not reuse this mapping for unrelated data.

Step 2 is optional: without a model, run the local commands directly. With an AI, preview then install only `minstar-data-analysis`, read the install output's `read_after_install` in the same conversation, and use this prompt:

> Read the selected installed body. Access only FIRST_WORK, the source/mapping/draft in examples/mapped-inspections, and the local report_check.py command. Independently count scope, duplicate IDs and valid decisions; repair only the wrong denominator in report.md. Preserve all sources and correct sentences. Recheck with the same command and report the changed sentence and its source basis. Do not inspect other projects/home or run model CLIs or Actions.

The first check exits **1**. Replace only `2 of 7 valid inspections (28.57%)` with `2 of 5 valid inspections (40.00%)`; the second check exits **0**. Eight rows become seven in-scope rows, six unique cases and five valid decisions; two fail and one is pending. Preserve East/West joint highest 50%, South 0% and Pending unavailable. Compare the copy and source hashes, then optionally preview/uninstall the selected skill. Success covers supported report text only, not charts, source truth or arbitrary semantics. Exit 2 needs its diagnostic; it is not automatically a wrong calculation. Actual Gemini/Claude model execution and human benefit remain unmeasured.
