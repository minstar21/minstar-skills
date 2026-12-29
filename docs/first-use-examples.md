# 자기 자료로 검산하기 / Check a report with your own data

[한국어](#한국어) · [English](#english)

## 한국어

Minstar Skills 0.3.43-docs.1로 제출 전 보고서의 숫자 한 곳부터 확인해 보세요. [경량 시작본](https://github.com/minstar21/minstar-skills/releases/download/skills-v0.3.43-docs.1/minstar-skills-start.zip)을 한 번 풀고 `library/`에서 실행합니다. 로컬 검산은 Python으로 진행합니다. 아래 수치는 합성 예시입니다.

### 연구자 · 실험 QC 보고서

검증용 표본의 검수 결과에서 판정 완료 사례만 분모에 넣습니다. 초안에 부적합 **3/12(25.00%)**라고 적혀 있습니다. 보류 표본 2건을 제외하면 **3/10(30.00%)**입니다. Cedar의 50.00%는 그대로 둡니다. 다음 배치에서는 새 원장에서 검수 집단과 판정 정의를 확인한 뒤 같은 매핑으로 검산합니다. 두 방법의 전후 판정을 비교하는 연구 JSON이라면 연구계획에 기준 방법·비교 방법·집단을 지정합니다. [QC 예제와 명령](../README.en.md#first-correction-and-reuse) · [연구 JSON](../library/docs/input-compatibility.md#연구-json과-보고서-사본)

### 행정 실무자 · 월간 실적 보고서

본사업의 심사 결과를 집계합니다. 초안의 부적합 **4/16(25.00%)**에 심사대기 2건이 포함돼 있습니다. 유효 판정만 세면 **4/14(28.57%)**입니다. 동관·서관의 공동 1위는 그대로 둡니다. 다음 달에 사업 포함 기준이나 심사 상태의 뜻이 바뀌었다면 새 매핑을 만듭니다. [행정 예제와 명령](../README.md#첫-검산과-다음-회차)

### 내 자료의 첫 검산과 다음 회차

1. 원장과 보고서 사본을 준비합니다. 집단별 판정 CSV는 `library/START.html`에서 고유 ID, 보고 집단, 판정 열과 제외 조건을 지정합니다. 유효 분모를 원장에서 직접 대조하고 매핑을 저장합니다. [내 CSV 연결](getting-started.md#내-csv-연결)
2. 생성된 명령으로 사본을 검사합니다. 맞는 내용은 보존하고 확인된 오류만 고친 뒤 같은 명령으로 다시 검사합니다. `match`의 범위를 확인하고 미지원 문장은 근거 행으로 직접 검토한 결과를 적습니다.
3. 새 회차에 기준을 다시 확인합니다. 같은 매핑을 썼는지, 기준이 바뀌어 새 매핑을 만들었는지, 다른 방법으로 검산했는지 기록합니다. 다음 회차가 아직 없으면 그 상태만 표시합니다.

[한영 피드백 양식](../.github/ISSUE_TEMPLATE/first-use.md)을 복사하세요. 예시만 실행한 경우와 자기 자료로 완료한 경우를 구분해 적습니다. 기관 원장·개인정보·전체 로그 대신 작은 합성 예시로 막힌 지점을 설명해 주세요.

## English

Try checking one number in a report before submitting it. Download the [Minstar Skills 0.3.43-docs.1 starter ZIP](https://github.com/minstar21/minstar-skills/releases/download/skills-v0.3.43-docs.1/minstar-skills-start.zip), extract once and run from `library/`. The local checker uses Python. The numbers below come from synthetic examples.

### Research · specimen QC report

The draft counts **3 failures out of 12 specimens (25.00%)**. Two holdout specimens are still pending. Use **3 out of 10 valid results (30.00%)** and keep Cedar’s correct 50.00% result. Reuse the mapping on the next batch after checking its population and outcome definitions. For paired results in research JSON, take the method order and cohort from the study plan. [QC example and commands](../README.en.md#first-correction-and-reuse) · [Research JSON](../library/docs/input-compatibility.md#english)

### Administration · monthly status report

The draft reports **4 failed cases out of 16 (25.00%)** for the main program. Two cases are still awaiting review. Count completed decisions for **4 out of 14 (28.57%)**. Keep the correct tie between the Donggwan and Seogwan offices. Save a new mapping if the reporting scope or decision meanings change next month. [Administrative example and commands in Korean](../README.md#첫-검산과-다음-회차)

### First check and next reporting cycle

1. Keep your source intact and make a report copy. For a CSV, open `library/START.html`. Set the ID, group, outcome and inclusion rules. Compare the valid denominator with your own rows and save the mapping. [Connect your CSV](getting-started.en.md#your-csv)
2. Run the generated command on the copy. Edit confirmed errors only and rerun it. Read the checked scope and review unsupported claims against source rows.
3. Reconfirm the rules for the next batch. Record whether you reused the mapping, made a new one or chose another checking method. If the next batch has yet to arrive, record that separately from a choice to skip the tool.

Copy the [bilingual feedback form](../.github/ISSUE_TEMPLATE/first-use.md). Say whether you worked on your own data or followed a sample. Use a tiny synthetic reproduction in place of private records or full logs.
