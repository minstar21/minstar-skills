# Minstar Agent Skills

[English](README.en.md) · [사용 안내](docs/user-guide.md) · [다른 업무의 스킬 선택](docs/skill-map.md)

**AI에게 일을 맡길 때 함께 주는 작업 설명서입니다.** 연구 검토, 데이터 분석, 행정 보고서 작성, 코드 수정에 필요한 작업 지침 11개와 선택용 묶음 7개가 있습니다. 필요한 것만 현재 프로젝트에 설치합니다.

## 받기

<!-- releases:start -->
[스킬 ZIP 받기: skills-v0.3.35](https://github.com/minstar21/minstar-agent-skills/releases/download/skills-v0.3.35/minstar-agent-skills.zip) · [판본·체크섬·검증 결과](https://github.com/minstar21/minstar-agent-skills/releases/tag/skills-v0.3.35)

비공개 저장소 읽기 권한이 필요합니다. 이전 ZIP은 자동 갱신되지 않습니다. [지원 범위](docs/support.md) · [이전 배포와 평가](https://github.com/minstar21/minstar-agent-skills/blob/skills-v0.3.35/docs/evaluation-history.md)
<!-- releases:end -->

## 내 자료로 바로 시작

이미 목적과 자료가 있으면 **아래 연습을 거치지 않고 현재 과제부터 진행합니다.** AI에게 작업 폴더·자료·원하는 결과 파일을 알려 주세요.

> 작업 폴더는 [경로]입니다. [자료 파일]로 [목적]에 맞는 [결과 파일]을 작성하세요. 제공한 Minstar 라이브러리 [경로]의 업무 목록에서 필요한 스킬만 골라 본문을 읽고 작업하세요. 원자료·기존 초안은 보존하고 요청한 결과물만 남기세요. 자료에 없는 값은 채우지 말고 남은 확인을 짧게 적으세요.

이번 대화에서 제공된 `SKILL.md`를 읽어 쓸 수 있으면 파일 복사 설치를 생략할 수 있습니다. 직접 읽기는 현재 대화에서의 사용이며 설치 완료나 다음 대화의 자동 발견을 뜻하지 않습니다. 프로젝트에 계속 둘 필요가 있거나 설치를 요청한 경우에만 [선택·설치 안내](docs/choose-skills.md)를 따릅니다. 특정 스킬명·정답을 미리 정할 필요는 없습니다. [업무별 역할](docs/skill-map.md)에서 겹치는 절차를 확인하고, 계산·문서 작성·검토 중 현재 요청에 필요한 부분만 사용합니다.

예제 자료·`FIRST_WORK`·로컬 검사기는 연습 또는 지원되는 수치 검산이 필요할 때 선택합니다. 자기 자료의 업무를 끝내기 위해 별도 예제 보고서나 변환 파일을 먼저 만들 필요는 없습니다.

## 자료 없이 연습하기: 실적표로 월간 보고서 작성

여섯 건의 합성 업무 자료로 `FIRST_WORK/report.md` 한 편을 만듭니다. 완료·진행 중·확인 대기를 구분하고, 정하지 않은 담당자와 기한을 남기는 연습입니다. 사용하는 AI는 먼저 로그인해 둡니다. 아래는 **Windows PowerShell·Codex 기준**이며, Python 도구의 실행 확인 환경은 Windows x64 · Python 3.12.12입니다. [지원 환경과 다른 호스트](docs/support.md)

### 1. ZIP을 받고 압축 풀기

위의 **스킬 ZIP 받기**를 누릅니다. 다운로드가 끝나면 파일을 마우스 오른쪽 버튼으로 눌러 **모두 압축 풀기**를 선택합니다. 현재 비공개 저장소이므로 GitHub 읽기 권한이 필요합니다.


압축을 푼 폴더에서 `README.md`, `scripts`, `skills`가 보이면 준비됐습니다. 안에 같은 이름의 폴더가 한 번 더 있으면 그 안으로 들어갑니다. 파일 확인 방법과 Python 준비는 [그림 없이 따라가는 폴더·터미널 안내](docs/user-guide.md#폴더와-터미널-준비)에 있습니다.

### 2. 작업 폴더와 자료 준비

이 폴더의 빈 곳에서 오른쪽 버튼 → **새로 만들기 → 폴더**로 `FIRST_WORK`를 만듭니다. `examples/monthly-report` 안의 `work.csv`, `brief.md` 두 파일을 복사해 `FIRST_WORK`에 붙여 넣습니다. 원본 예제는 보존합니다.

```text
압축을 푼 폴더
├─ README.md
├─ scripts
├─ skills
├─ examples/monthly-report     ← 복사할 예제
└─ FIRST_WORK
   ├─ work.csv                ← 작업할 사본
   └─ brief.md
```

### 3. 필요한 설명서 하나 설치

`README.md`가 있는 폴더의 파일 탐색기 주소 표시줄을 누르고 `powershell`을 입력한 뒤 Enter를 누릅니다. 열린 창에 아래 명령을 복사해 붙여 넣고 Enter를 누릅니다. `FIRST_WORK`는 방금 만든 폴더 이름입니다.

```text
python -B scripts/manage.py install --skills minstar-admin-report --runtime codex --scope project --project FIRST_WORK
```

먼저 바뀔 파일 목록만 보여줍니다. 출력의 `destination`이 `FIRST_WORK`를 가리키고 `apply`가 `false`인지 봅니다. `changes`는 설치할 파일 목록입니다. 경로가 맞으면 다음을 실행합니다.

```text
python -B scripts/manage.py install --skills minstar-admin-report --runtime codex --scope project --project FIRST_WORK --apply
```

위 명령이 오류 없이 끝나면 상태를 확인합니다.

```text
python -B scripts/manage.py status --runtime codex --scope project --project FIRST_WORK
```

첫 명령에 오류가 있으면 멈춥니다. 성공 후 상태 조회 명령에서 설치된 파일의 `status`가 `ok`이면 파일 상태가 일치합니다. 출력은 아래와 같은 모양이며 경로와 파일 수는 환경에 따라 달라집니다.

```json
[{"path": ".agents/skills/minstar-admin-report/SKILL.md", "status": "ok"}]
```

### 4. AI에게 보고서 작성 요청

Codex에서 **FIRST_WORK 폴더를 작업 프로젝트로 선택**합니다. 다음 요청을 붙여 넣습니다. 현재 대화가 그 폴더에 접근할 수 있으면 그대로 이어가도 됩니다.

> 이 폴더의 .agents/skills/minstar-admin-report/SKILL.md를 읽고, brief.md의 요구에 따라 work.csv로 report.md를 작성해 주세요. 원자료와 기존 정상 문장은 보존하고, 수치의 근거와 다음 업무를 짧게 설명하세요. 확인되지 않은 담당자·기한·승인을 만들어 넣지 마세요. 다른 프로젝트는 변경하지 마세요.

### 5. 첫 결과물 확인

`FIRST_WORK/report.md`가 생겼는지 확인하고 AI나 텍스트 편집기로 엽니다. **업무 현황·확인할 일·다음 업무**를 찾을 수 있어야 합니다. 완료·진행 중·확인 대기 합계가 CSV의 업무 수와 같은지, 빈 담당자와 기한을 임의로 채우지 않았는지 봅니다. 이 연습은 표준 텍스트 보고서 작성이며 별도 수치 검사기 실행은 필수가 아닙니다.

자기 자료로 바꾸려면 `work.csv`와 `brief.md` 대신 실제 자료·서식·저장할 파일을 알려 주세요. 같은 프로젝트의 설치된 스킬은 다시 설치하지 않아도 됩니다. 다른 종류의 업무라면 아래 목록에서 필요한 것만 선택합니다.

## 다른 작업

| 업무 | 스킬 |
|---|---|
| 요청 정리 | [minstar-clarify-intent](skills/minstar-clarify-intent/SKILL.md) |
| 작업 범위 점검 | [minstar-task-focus](skills/minstar-task-focus/SKILL.md) |
| 결과 설명·인수인계 | [minstar-project-report](skills/minstar-project-report/SKILL.md) |
| 연구 근거 검토 | [minstar-research-review](skills/minstar-research-review/SKILL.md) |
| 데이터 전처리 | [minstar-data-prepare](skills/minstar-data-prepare/SKILL.md) |
| 데이터 분석·검산 | [minstar-data-analysis](skills/minstar-data-analysis/SKILL.md) |
| 차트 작성·검토 | [minstar-data-visualization](skills/minstar-data-visualization/SKILL.md) |
| 코드 검토·정리 | [minstar-code-review](skills/minstar-code-review/SKILL.md) |
| 코드 수정 | [minstar-code-edit](skills/minstar-code-edit/SKILL.md) |
| 행정 문서 작성 | [minstar-admin-report](skills/minstar-admin-report/SKILL.md) |
| 프로젝트 지침 관리 | [minstar-skill-update](skills/minstar-skill-update/SKILL.md) |

기존 프로젝트 지침으로 충분하면 추가 설치 없이 작업합니다.

## 다음에 볼 안내

- [사용 안내](docs/user-guide.md): 폴더·Python 준비, 첫 결과물 확인, 문제 해결.
- [선택·설치 옵션](docs/choose-skills.md): 다른 호스트, 프로젝트·사용자 설치, 갱신·제거.
- [로컬 보고서 검사기](docs/report-check.md): 지원 형식의 CSV·연구 JSON과 보고 수치를 대조할 때만 선택합니다.
- [교정을 다음 작업에 반영](skills/minstar-skill-update/SKILL.md): 이번 수정과 계속 쓸 프로젝트 규칙을 구분합니다. 전역·다른 프로젝트 갱신은 해당 범위가 허용된 때 진행합니다.
- [평가 기록](https://github.com/minstar21/minstar-agent-skills/blob/skills-v0.3.35/docs/evaluation-history.md): 설치·파일 확인과 실제 모델 성과를 구분합니다. 자동 스킬 선택, 모든 모델의 정확도 향상, 시간·토큰 절약은 보장하지 않습니다.

현재 비공개 베타이며 MIT 라이선스입니다. 설치·검사 도구에는 추가 패키지·API 키가 필요하지 않습니다. AI 작업은 사용하는 호스트의 계정·권한·요금을 따릅니다. 실제 기관 자료·인증정보·개인정보는 예제나 공통 스킬에 넣지 않습니다. **실제 비공개 보안 제보 경로 마련과 소유자 공개 승인은 공개 전 필수 조건입니다.**

[개발 완료 범위·남은 한계](docs/release-closeout.md#최종-판정) · [지원 범위](docs/support.md) · [호스트별 확인 범위](docs/runtime-compatibility.md) · [보안](SECURITY.md) · [자료 취급](PRIVACY.md) · [공개 준비](docs/public-readiness.md) · [라이선스](LICENSE) · [외부 출처](NOTICE.md)

0.3.33의 새 연구·행정 과제에서 AI가 스킬을 직접 골라 읽고 요청 문서 두 편을 완성했습니다. 독립 검토에서 원자료·수치·상태·산출물을 확인했습니다. 설치나 배포 예제 사용은 없었으며 실제 사람·모든 모델의 자동 선택을 검증한 결과는 아닙니다. [새 자료 점검](https://github.com/minstar21/minstar-agent-skills/blob/skills-v0.3.35/evals/fresh-purpose0334/README.md) · [예제 첫 사용](https://github.com/minstar21/minstar-agent-skills/blob/skills-v0.3.35/evals/beginner0333/README.md)
