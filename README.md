# Minstar Skills

**연구자와 행정 담당자를 위한 보고서 검산 도구** · [English](README.en.md)

[경량 시작본 ZIP](https://github.com/minstar21/minstar-skills/releases/latest/download/minstar-skills-start.zip) · [0.3.43 전체본 ZIP](https://github.com/minstar21/minstar-skills/releases/download/skills-v0.3.43/minstar-skills-public.zip) · [릴리스 기록과 체크섬](https://github.com/minstar21/minstar-skills/releases/latest)

경량 시작본을 한 번 풀고 브라우저에서 [`library/START.html`](library/START.html)을 엽니다. 자기 원장과 보고서 사본을 연결하고 **`library/` 폴더**에서 검산 명령을 실행하세요. 확인된 오류만 사본에서 고치고 같은 명령으로 다시 검사합니다. 로컬 검산에는 Python만 필요합니다. 0.3.43 전체본에는 당시 평가와 감사 기록이 들어 있습니다.

**부적합 4건의 분모 오류**　초안 **4/16 (25.00%)** → 심사대기 2건 제외 → 사본 **4/14 (28.57%)** → 같은 명령으로 `match`. 동관과 서관은 모두 40.00%로 공동 1위입니다. 이 문장은 그대로 둡니다.

[내 CSV 연결](docs/getting-started.md#내-csv-연결) · [연구 JSON 검산](library/docs/input-compatibility.md) · [지원 환경](library/docs/support.md) · [연구·행정 적용 예시](docs/first-use-examples.md) · [피드백 양식](.github/ISSUE_TEMPLATE/first-use.md)

## 바로 시작

| 목적 | 첫 작업 |
|---|---|
| 원장과 보고서의 수치 대조 | 아래 명령 또는 내려받은 [START.html](library/START.html)의 **직접 검산** |
| AI와 이번 보고서만 검토 | [시작 프롬프트](#도구별-시작-프롬프트)로 필요한 본문만 읽기 |
| 팀 프로젝트에서 반복 사용 | [설치 미리보기 → 적용 → 상태 확인](docs/getting-started.md#프로젝트-설치) |

### 첫 검산과 다음 회차

1. `library/`에서 PowerShell을 엽니다. 아래 합성 예시를 따라갈 때만 새 `work` 폴더를 만들고 [행정 예제](library/examples/csv-reuse/admin)의 `source-1.csv`, `report-1.md`, `source-2.csv`, `report-2.md` 네 파일을 **복사**합니다. 예제 위치는 `library/examples/csv-reuse/admin/`입니다. 자기 자료가 있으면 [열과 대상 지정](docs/getting-started.md#내-csv-연결)부터 시작하세요.
2. `source-1.csv`에서 본사업만 고릅니다. 접수키별로 적합과 부적합만 분모에 넣고 심사대기는 뺍니다. 유효 판정이 없는 대기관도 보고 대상입니다. 이 기준을 새 파일에 저장합니다.

```text
python -X utf8 -B scripts/csv_setup.py create work/source-1.csv --id 접수키 --group 업무관 --status 심사상태 --pass 적합 --fail 부적합 --missing 심사대기 --groups 동관 서관 남관 대기관 --where 사업구분=본사업 --output work/mapping.json
```

3. 매핑 저장이 성공하면 보고서 사본을 검사합니다.

```text
python -X utf8 -B scripts/report_check.py table work/source-1.csv work/report-1.md --mapping work/mapping.json --lang ko --format summary
```

4. 첫 결과는 `status=calculation_error`, 종료 `1`입니다. `facts`의 `valid=14`, `failed=4`를 원장과 대조하세요. **사람이나 AI가** `work/report-1.md`의 `16건 중 4건(25.00%)`만 `14건 중 4건(28.57%)`으로 바꾸고 저장합니다. **3번을 다시 실행**해 `status=match`, `exit_code=0`을 확인하세요.
5. 다음 원장의 열·집단·판정·제외 기준이 같은지 확인합니다. 바뀌면 새 이름으로 매핑을 만듭니다. 예제의 둘째 회차는 같은 기준을 사용합니다.

```text
python -X utf8 -B scripts/report_check.py table work/source-2.csv work/report-2.md --mapping work/mapping.json --lang ko --format summary
```

정상 출력은 `match`, 2/10, 서관 50.00%입니다. 두 문단을 그대로 둡니다. 종료 `2`가 나오면 [입력 오류와 미지원 구절](library/docs/report-check.md)을 구분하세요. 본문 검사에서는 별도 표·차트, 인과 해석, 업무 규칙 자체를 확인하지 않습니다.

## 도구별 시작 프롬프트

Codex·Gemini·Claude Code에서 프로젝트를 열고 목적 한 줄만 바꾸세요. 외부 링크를 읽지 못하면 압축을 푼 위치를 알려 주세요.

```text
https://github.com/minstar21/minstar-skills
목적: [원자료·초안으로 검토할 지표와 원하는 결과물]
허용된 프로젝트 지침을 먼저 확인하고 부족한 절차의 SKILL.md만 읽으세요. 설치와 예제는 생략하세요.
원자료에서 집단·판정·분모를 확인하고 지원 형식이면 library/에서 검사하세요. 미지원 항목은 근거 행으로 직접 대조하고 자료가 빠졌으면 해당 판단만 보류하세요.
원본과 맞는 문장을 보존하고 사본의 오류만 고쳐 같은 기준으로 다시 확인하세요. 수정 위치와 확인 범위를 짧게 알려 주세요.
```

반복 설치 옵션은 Codex `--runtime codex`, Gemini `--runtime gemini`, Claude Code `--runtime claude`입니다. `choose`는 고정된 후보를 표시합니다. 실제 선택은 AI와 사용자가 합니다. [경로와 재사용 방법](docs/getting-started.md)

## 업무별 스킬

| 업무 | 스킬 ID |
|---|---|
| [문서·이미지·영상 디자인](library/skills/minstar-visual-design/SKILL.md) | `minstar-visual-design` |
| [요청 정리](library/skills/minstar-clarify-intent/SKILL.md) | `minstar-clarify-intent` |
| [작업 범위 점검](library/skills/minstar-task-focus/SKILL.md) | `minstar-task-focus` |
| [결과 설명·인수인계](library/skills/minstar-project-report/SKILL.md) | `minstar-project-report` |
| [연구 근거 검토](library/skills/minstar-research-review/SKILL.md) | `minstar-research-review` |
| [데이터 전처리](library/skills/minstar-data-prepare/SKILL.md) | `minstar-data-prepare` |
| [분석·보고 수치 검산](library/skills/minstar-data-analysis/SKILL.md) | `minstar-data-analysis` |
| [차트 작성·검토](library/skills/minstar-data-visualization/SKILL.md) | `minstar-data-visualization` |
| [코드 검토](library/skills/minstar-code-review/SKILL.md) | `minstar-code-review` |
| [코드 수정](library/skills/minstar-code-edit/SKILL.md) | `minstar-code-edit` |
| [행정 보고서 작성](library/skills/minstar-admin-report/SKILL.md) | `minstar-admin-report` |
| [대화 교정 반영](library/skills/minstar-skill-update/SKILL.md) | `minstar-skill-update` |

기존 지침으로 충분한 단순 작업에는 설치를 생략하세요. 연구 검토는 비교·가설·해석, 데이터 분석은 집계·분모, 행정 보고는 기관 서식·후속 업무에 씁니다. 모든 스킬을 한꺼번에 읽을 필요는 없습니다.

## 검증과 문의

지원하는 보고 서식과 산식은 [검산 안내](library/docs/report-check.md)에 있습니다. 같은 호스트의 AI 첫 사용과 익명 비교에서 적용 우세·동률·열세가 모두 나왔습니다. Gemini·Claude는 파일 배치를 확인했고 실제 자동 선택과 사람의 업무 개선은 미측정입니다. [평가 원본과 한계](docs/evaluation-summary.md) · [기능과 설계 근거](docs/product-overview.md)

## 피드백과 유지보수

[피드백 양식](.github/ISSUE_TEMPLATE/first-use.md)에 자기 자료의 첫 검산 결과, 다음 회차 재사용 여부, 막힌 단계와 실제 결과를 적어 주세요. 다음 회차가 아직 없다면 표시하고, 오류 재현에는 작은 합성 자료를 사용하세요. 일반 질문은 [Issues](https://github.com/minstar21/minstar-skills/issues)로 받습니다.

설치·자료 연결·검산·재사용 과정에서 재현된 오류, 지원 환경 변경, 보안 문제를 우선합니다. 기존 안내와 스킬을 먼저 보완하고, 새 기능은 반복 수요가 확인되면 검토합니다.

[취약점 비공개 제보](SECURITY.md) · [배포와 해시](PUBLICATION.md#release-checklist) · [MIT](LICENSE) · [저작권 고지](NOTICE.md)
