# Minstar 작업 스킬 라이브러리 / Minstar work skills

연구·행정·데이터 작업에 쓸 지침을 프로젝트별로 골라 사용합니다. `library/minstar-agent-skills.zip`을 풀고 내부 README에서 업무와 스킬 하나를 고르세요. 설치 미리보기로 대상과 충돌을 확인한 뒤 적용하고, 선택한 본문을 읽어 실제 작업을 이어갑니다. 기존 프로젝트 지침으로 충분하면 추가 설치를 생략합니다.

CSV·연구 JSON의 보고 수치를 검산하려면 내부 START.html의 선택 도구를 사용하세요. 도구 사용법을 연습할 때는 [CSV 실습](DEMO.md)을 참고합니다.

## 준비

이 ZIP과 안쪽 `library/minstar-agent-skills.zip`을 새 폴더에 풉니다. 이후 명령은 안쪽의 scripts/·examples/가 보이는 폴더에서 실행합니다. 실행 확인 환경은 Windows x64 Python3.12.12입니다. Python 텍스트 읽기는 -X utf8, PowerShell은 Get-Content -Encoding utf8, 프로그램의 출력 캡처는 UTF-8을 사용하세요.

## 실제 과제

1. TASK에서 목표·필수 산출물·원자료·변경 금지 대상을 확인합니다. 충분히 적혀 있으면 새 계획서·체크리스트 파일을 추가하지 않습니다.
2. 안쪽 README의 **업무별 선택·스킬 목록**에서 빠진 절차를 고릅니다. 연구 설계·인과 해석은 연구 검토, 집계·분모는 데이터 분석, 기관 서식·후속 업무는 행정 보고가 후보입니다. 필요한 절차가 이미 충분하면 추가 설치·본문 읽기를 생략합니다. 다른 절차가 필요할 때만 본문을 더 읽습니다.
3. 설치가 필요하면 아래 PROJECT_PATH·SELECTED_SKILL·TASK_HOME을 실제 값으로 바꿔 미리보기를 확인합니다. PROJECT_PATH는 기존 과제 폴더입니다. **접근 범위가 과제 폴더로 제한된 경우 TASK_HOME도 그 안에 만들고 첫 미리보기부터 지정합니다.** 생략하면 기존 사용자 스킬 파일을 대조하므로 과제 밖을 읽을 수 있습니다.

```text
python -X utf8 -B scripts/manage.py install --skills SELECTED_SKILL --runtime codex --project "PROJECT_PATH" --home "TASK_HOME"
```

같은 install 끝에 --apply를 붙여 적용한 뒤 read_after_install의 선택 본문을 읽고 현재 TASK를 계속합니다. 일반 프로젝트에서 기존 홈 대조가 허용되면 --home을 생략할 수 있습니다. 스킬을 아직 못 골랐다면 `python -X utf8 -B scripts/manage.py choose --task research --runtime codex --project "PROJECT_PATH"`를 사용합니다. task는 research/administration/data/software/report/review/maintenance 중 하나로 바꿉니다. choose는 --home을 받지 않으며, 출력된 install 명령도 폴더 한정 작업에서는 실행 전에 --home "TASK_HOME"을 붙입니다. 이미 이름을 정했다면 choose는 생략합니다. Gemini/Claude는 runtime 파일 배치 옵션을 바꾸며 실제 CLI 효과는 별도입니다.

4. 원자료와 해당 과제의 규칙으로 계산·수정합니다. 제공 검사기의 지원 입력·산식이 맞을 때만 사용합니다. paired CSV·예산표처럼 지원 형식과 다르면 원자료를 직접 집계하고 산식·범위·근거를 대조하세요. 검사 통과를 위해 업무 자료를 데모 형식으로 억지 변환하지 않습니다. 실제 새 과제에는 데모의 종료1→0이나 보고서 첫 문구만 고치는 절차를 강제하지 않습니다.
5. TASK가 요구한 항목을 빠짐없이 마치고 원본·정상 문장을 보존했는지 확인합니다. 독자가 수치·판단·현재 상태의 근거를 찾을 수 있게 연결하고 요청한 파일과 짧은 검증 범위만 제출합니다. 실습·프로젝트 수리·불필요한 보고서·차트를 추가하지 않습니다.

호스트의 파일 접근 권한은 별도로 설정합니다. 설치된 본문이 허용 범위 밖이면 먼저 읽지 말고 범위를 확인합니다. 지침 이름·설치 성공만으로 실제 적용이나 모델 성능을 입증하지 않습니다.

## 보존과 공개 조건

동봉 라이브러리는 SNAPSHOT.json의 library_sha256과 내부 RELEASE.json으로 판본을 확인합니다. evidence/의 과거 원본 hash와 현재 사본 public_sha256을 구분합니다. 과거 결과를 현재 판본의 모델 재실행으로 표시하지 않습니다. Git 이력은 포함하지 않습니다. LICENSE·NOTICE와 내부 고지를 유지합니다. **실제 비공개 제보 경로 확보와 소유자 승인 전 공개하지 않습니다.**

## English

Extract the nested library and use its README to choose instructions for research, data work or administrative writing. Preview installation into your project, read the selected skill and continue the actual task. Skip additions when current rules suffice. CSV and research-JSON report checking are optional tools in START.html; confirm outcome meanings and scope explicitly.

If a TASK, sources and requested outputs are supplied, follow the actual-task route above; use DEMO.md only to learn the built-in example. Extract the nested library and work from its scripts/examples root. Use UTF-8 for text reads/capture. Select only missing procedures from the catalog; skip additional installation/body reading when none is needed. Preview/install into an existing authorized project. For task-folder-only access, create TASK_HOME inside that folder and pass --home from the first preview: omitting it can read existing user-skill files for conflict checking. Replace placeholders with actual values, apply the reviewed command and read the selected read_after_install body. choose is optional when undecided, accepts a single listed task/runtime/project, and does not accept --home. Add --home "TASK_HOME" to its generated install command before previewing in a folder-only task.

Match any checker to the actual schema and formulas. When unsupported, calculate directly from supplied records and rules; do not force paired-model or budget data into inspection-demo formats. Complete every requested output, preserve sources and correct text, and link evidence without extra practice or artifacts. No fixed skill or expected diagnostic exit is required for a new task. Identify the included library by SNAPSHOT.json and its inner RELEASE.json; distinguish historical evidence from current code and retain license notices. Real private intake and owner approval are still public-release prerequisites.

## Validation scope / 확인 범위

In eight fresh AI sessions (two new tasks × two requested models × two conditions), no-Minstar-body and snapshot0.1.3 each scored40/40 fact groups with zero omissions/overedits; no additional accuracy effect was detected. Common host instructions remained, each combination ran once, and one first preview touched existing-user skill hashes before an isolated retry. See the [design, artifacts and limits](https://github.com/minstar21/minstar-agent-skills/blob/main/docs/skill-ablation-review.md). This guide removes the duplicate choose step after catalog selection and makes isolated-home handling explicit; the comparison concerns snapshot0.1.3 only. Current package identity and functional changes are separate; no new model-effect result follows from them. Public intake and owner approval remain prerequisites.
