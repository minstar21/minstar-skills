# 스킬 선택과 설치

처음 사용하는 경우 [사용 안내](user-guide.md)에서 준비부터 첫 작업까지 순서대로 따라가세요. 이 페이지는 선택 옵션과 설치 범위를 자세히 설명합니다.

자기 자료가 있으면 [현재 목적부터 시작](../../README.md#바로-시작)합니다. 이번 대화에서 허용된 라이브러리 본문을 직접 읽어 쓸 수 있으면 복사 설치는 생략할 수 있습니다. 프로젝트에서 계속 쓸 파일이 필요하거나 설치 요청이 있을 때 아래 명령을 사용합니다.

현재 작업에 필요한 스킬 하나부터 고릅니다. 이미 설치된 본문을 읽을 수 있거나 프로젝트 지침으로 충분하면 바로 작업을 진행합니다. 전체 목록과 업무 이름은 [README](../../README.md#업무별-스킬), 겹치는 역할은 [스킬별 역할](skill-map.md)에서 확인하세요.

## 업무 선택

| 하려는 일 | 먼저 볼 스킬 |
|---|---|
| 논문·연구계획·실험 결과 검토 | 연구 근거 검토 (`minstar-research-review`) |
| 표 정제·병합 / 수치 계산 / 차트 | 데이터 전처리 / 데이터 분석·검산 / 차트 작성·검토 중 해당 작업 |
| 문서·이미지·영상 구성과 스타일 | 시각 디자인 (`minstar-visual-design`) |
| 기획·회의·실적 문서 작성 | 행정 문서 작성 (`minstar-admin-report`) |
| 작업 결과를 설명하거나 인계 | 결과 설명·인수인계 (`minstar-project-report`) |
| 코드 수정 / 코드·파일 정리 검토 | 코드 수정 / 코드 검토·정리 중 해당 작업 |
| 요청이 모호함 / 범위가 벗어남 / 지침을 갱신 | 요청 정리 / 작업 범위 점검 / 프로젝트 지침 관리 중 해당 작업 |

이름을 정했으면 아래 설치 미리보기로 갑니다. 고르기 어려우면 `library/`에서 다음 명령으로 업무별 후보를 봅니다. `choose`는 파일을 쓰지 않으며 고정 분류와 스킬 설명을 보여 줍니다.

```text
python -B scripts/manage.py choose --task research --runtime codex --scope project --project "PROJECT_PATH"
```

`--task`는 `research`, `administration`, `data`, `software`, `report`, `review`, `maintenance`, `design`을 지원합니다. 후보 전체를 설치할 필요는 없습니다. 분석만 필요하면 `choose --task data --skills minstar-data-analysis`처럼 좁힐 수 있습니다. 프로필은 여러 스킬을 묶어 설치할 때 쓰는 목록이며 `core`도 선택 사항입니다.

## 설치 미리보기와 적용

공개 ZIP의 `library` 폴더에서 실행하며 `PROJECT_PATH`를 기존 작업 폴더로 바꿉니다.

```text
python -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "PROJECT_PATH"
```

미리보기의 설치 경로와 변경 파일·충돌을 확인합니다. 적용하려면 같은 명령 끝에 `--apply`를 붙입니다. 기존 파일이나 개인 수정과 충돌하면 내용을 보존하고 충돌 원인을 먼저 확인합니다.

여러 스킬이 필요하면 이름을 **공백으로 구분**합니다. 쉼표로 연결하지 않습니다.

```text
python -B scripts/manage.py install --skills minstar-research-review minstar-project-report --runtime codex --scope project --project "PROJECT_PATH"
```

설치 범위는 아래에서 한 번 정합니다. 일반적인 첫 사용은 프로젝트 설치입니다.

| 목적 | 옵션 | Codex·Gemini 설치 위치 |
|---|---|---|
| 현재 프로젝트에서 사용 | `--scope project --project "PROJECT_PATH"` | `PROJECT_PATH/.agents/skills` |
| 사용자 공통으로 사용 | `--scope user --home "USER_HOME"` | `USER_HOME/.agents/skills` |

`--home`은 사용자 홈을 지정합니다. **프로젝트 설치에서 `--home`을 붙여도 설치 범위는 프로젝트로 유지됩니다.** 이때는 기존 사용자 스킬과의 충돌·상속을 조회할 홈만 바뀝니다. 폴더 접근이 제한되면 허용된 과제 안에 업무 홈 경로를 정하고(프로젝트 설치에서는 폴더를 미리 만들 필요 없음) 첫 미리보기부터 `--home "TASK_HOME"`을 붙입니다. 프로젝트에서만 쓸 때는 위 프로젝트 명령을 그대로 사용합니다.

임시 사용자 홈에 설치하라는 별도 요청이 있을 때만 다음을 사용합니다. 이 경우 `--project`는 필요하지 않습니다.

```text
python -B scripts/manage.py install --skills minstar-admin-report --runtime codex --scope user --home "TASK_HOME"
```

선택한 명령의 미리보기에서 목적지를 확인한 뒤 같은 명령에 `--apply`를 붙입니다. Claude는 설치 경로가 `.claude/skills`이며 범위 선택 방법은 같습니다.

Gemini CLI는 `--runtime gemini`, Claude Code는 `--runtime claude`를 사용합니다. Codex·Gemini의 프로젝트 경로는 `.agents/skills`, Claude는 `.claude/skills`입니다. `choose`의 복사 명령은 PowerShell 기준이며 bash/zsh에서는 `--shell posix`를 지정합니다.

성공 후 출력의 `read_after_install` 경로를 AI에 알려 주고 선택한 본문을 읽게 합니다. 같은 대화에서 계속할 수 있습니다. 이 경로가 허용 범위 밖이면 열기 전에 필요한 경로의 접근 권한을 확인합니다. AI의 자료 접근 범위는 호스트의 폴더·명령 권한으로 설정합니다.

## 실제 작업 요청

자료·완료 기준·보존 범위를 함께 전달합니다. 새 대화로 옮길 때는 프로젝트 경로도 적습니다.

> 작업 프로젝트: [경로]
> minstar-data-analysis를 사용해 원본 CSV의 월별 처리 건수와 완료율을 분석해 주세요. 완료율의 분모는 유효 건수이며 취소 건은 제외합니다. 중복 ID와 분모 0인 달을 확인하고, 계산을 다시 실행할 수 있는 코드와 결과 표를 기존 분석 폴더에 남겨 주세요. 원자료를 보존하고 계산 기준과 남은 확인을 짧게 설명해 주세요.

완료 기준에 맞춰 실제 산출물을 확인합니다. PDF·인쇄물의 실제 쪽수나 잘림 확인을 요청받았다면 최종 출력 형식에서 확인합니다. Markdown의 짧은 분량만 요청한 업무에 PDF 변환을 추가하지 않습니다. 문서 변환·앱 조작이 필요한 경우 현재 환경에서 승인된 도구를 사용합니다. [작은 예제](../examples/project-goals/README.md) · [보고서 수치 검사기(선택)](report-check.md)

## 목적만 전달

스킬이 준비된 프로젝트에서는 이름 대신 목적·자료·산출물·변경 범위를 전달할 수 있습니다.

> 작업 프로젝트: [경로]. [원자료 파일]로 [필요한 산출물]을 작성해 주세요. 기존 프로젝트 지침과 자료를 먼저 확인하고, 빠진 절차가 있으면 이 프로젝트에 설치된 스킬 목록·설명에서 필요한 것만 골라 사용하세요. 원자료와 다른 프로젝트는 보존하고, 이번에 바꿀 기준과 이후에도 유지할 기준을 구분해 주세요.

호스트가 목록을 제공하거나 허용된 프로젝트 스킬 경로를 읽을 수 있어야 합니다. 기존 지침으로 충분하면 스킬을 생략합니다. 목록이 없을 때는 제공 자료로 진행하며 일반 작업 중 새 스킬을 임의 설치하지 않습니다. 특정 스킬 선택·본문 읽기·실제 적용은 결과 기록에서 구분합니다.

## 상태·갱신·제거

```text
python -B scripts/manage.py status --runtime codex --scope project --project "PROJECT_PATH"
python -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "PROJECT_PATH" --update
python -B scripts/manage.py uninstall --skills minstar-research-review --runtime codex --scope project --project "PROJECT_PATH"
```

업데이트 ZIP은 새 폴더에 풀고 같은 프로젝트·스킬을 지정합니다. 갱신·제거도 기본은 미리보기이며 `--apply`를 붙여야 변경합니다. 개인 수정은 보존하고 lock 파일을 지워 충돌을 우회하지 않습니다.

프로젝트 설치가 기본입니다. 사용자 공통 설치는 `install --scope user`로 별도 선택합니다. 프로젝트 지침 템플릿이 필요하면 `--guidance codex|gemini|claude`를 추가해 미리 봅니다. 기존 지침은 보존하며 데이터·산식·기관 규칙은 프로젝트에 둡니다. 다른 프로젝트로 자동 전파하지 않습니다.

## English

Start with the actual goal and source files using the [own-materials route](../../README.en.md#first-task). Read permitted supplied bodies directly for the current conversation when sufficient; installation is a separate choice for a requested or persistent project copy. Choose needed roles using the [skill-role table](skill-map.md). If an installed skill or existing project guidance already suffices, continue the work. Optional `choose --task research|administration|data|software|report|review|maintenance|design` returns fixed candidates and preview commands; it does not inspect your project or install anything. Profiles are optional bundles.

### Goal-only request

In a project with skills already available, give the goal, source files, output and permitted changes:

> Project: [path]. Use [source files] to create [output]. Read the current project guidance first. If a procedure is missing, select only what is needed from this project's available skill names and descriptions. Preserve source data and other projects, and distinguish one-off changes from lasting project rules.

The host must expose the catalog or allow reads from the project skill directory. Skip extra skills when the request and existing guidance suffice. If none are available, continue with the supplied materials without installing skills automatically. Distinguish selection, body reading and actual application when reporting what was used.

For multiple skills, separate names with **spaces, not commas**.

```text
python -B scripts/manage.py install --skills minstar-research-review minstar-project-report --runtime codex --scope project --project "PROJECT_PATH"
```

Choose the installation scope once. Project installation is the normal first-use path.

| Purpose | Options | Codex/Gemini destination |
|---|---|---|
| Current project | `--scope project --project "PROJECT_PATH"` | `PROJECT_PATH/.agents/skills` |
| Shared user skills | `--scope user --home "USER_HOME"` | `USER_HOME/.agents/skills` |

`--home` sets the user home. **Adding it to a project command does not switch installation scope.** In project scope it changes only the home used to check inherited user skills and conflicts. For folder-only access, choose a `TASK_HOME` path inside the allowed task folder (no need to create it first for project installation) and pass `--home "TASK_HOME"` from the first preview. Keep the project command when the skills are for that project.

Only when explicitly asked to install into a temporary user home, use the following instead. No `--project` is needed.

```text
python -B scripts/manage.py install --skills minstar-admin-report --runtime codex --scope user --home "TASK_HOME"
```

Check the destination in the chosen command's preview, then append `--apply` to that same command. Claude uses `.claude/skills` with the same scope choices.

Use runtime `gemini` or `claude` as appropriate. Codex/Gemini use `.agents/skills`; Claude uses `.claude/skills`. Chooser commands default to PowerShell; use `--shell posix` for bash/zsh. After installation, ask the AI to read the selected `read_after_install` path and continue with the actual materials, goal and completion criteria. Check access if the path is outside permitted roots; host permissions control access to other files.

For example: “Use minstar-data-analysis to calculate monthly counts and completion rates from this CSV. Exclude cancellations from the denominator, check duplicate IDs and zero denominators, and leave reproducible code and a result table in the analysis folder. Preserve sources and state calculation rules and remaining checks.”

Use the status, install --update and uninstall commands above with the same project and runtime. Updates and removal remain previews until `--apply`; preserve local edits. User-wide installation (`--scope user`) and instruction templates (`--guidance codex|gemini|claude`) are separate choices. Keep project sources and institutional rules local. See [support and runtime limits](support.md) and evaluation history ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records)).
