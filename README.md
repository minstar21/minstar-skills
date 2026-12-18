# Minstar Skills

[English](README.en.md) · [ZIP 다운로드](https://github.com/minstar21/minstar-skills/releases/latest/download/minstar-skills-public.zip) · [처음부터 따라하기](docs/getting-started.md) · [일반 문의](https://github.com/minstar21/minstar-skills/issues) · [보안 제보](SECURITY.md)

**연구·행정·데이터 업무를 AI에게 맡길 때 필요한 작업 지침 12개입니다.** 원자료를 확인하고, 수치와 해석을 검토하고, 독자가 이해할 수 있는 결과물을 작성하도록 안내합니다. 필요한 지침만 현재 프로젝트에서 사용합니다.

## 유용한 업무와 완료 범위

연구 결과의 비교·결측·해석 검토, 행정 보고의 실적·예산·후속 업무 정리, 지원 CSV·JSON의 보고 수치 검산에 사용합니다. 전처리·차트·코드 검토 지침도 필요한 업무에 선택할 수 있습니다.

**첫 공개 범위는 완료했습니다.** 스킬 12개, 프로젝트별 설치, 한영 사용 안내, 지원 입력 검사기와 공개 배포를 제공합니다. 새 연구·행정 자료의 같은 호스트 AI 첫 사용 2건과 독립 검토에서 필요한 스킬 선택부터 문서 작성까지 확인했습니다.

**남은 한계:** 모든 업무·모델에서 정확도·시간·토큰이 개선된다는 효과는 미확인입니다. Gemini·Claude는 파일 배치 호환 범위이며 실제 CLI 효과는 미측정입니다. 자동 스킬 선택, 지원 형식 밖의 검산, 최신 문체 수정의 출력 효과, 두 번째 업무의 실제 재사용은 확인 범위를 구분해야 합니다. 상세 근거와 미실행은 [첫 사용 기록](verification/first-use019/README.md)에 있습니다.

**이후 유지관리:** 실제 사용 중 재현된 오류·작업 누락·안내 문제를 최소 사례와 함께 접수해 관련 범위만 수정합니다. 사용 사례가 뒷받침하지 않는 기능·스킬 추가와 정기적인 반복 벤치마크는 진행하지 않습니다. 일상 확인은 로컬에서 수행하며 Actions는 비활성화합니다.

## 도구별 시작 프롬프트

새 프로젝트 폴더를 사용하는 AI에서 연 뒤 아래 프롬프트를 붙여 넣으세요. 레포 주소는 그대로 두고 **작업 목적 한 줄만 바꾸면 됩니다.** AI가 현재 폴더의 자료와 지침을 확인해 필요한 스킬을 선택합니다. 원격 레포를 읽을 수 없으면 최신 ZIP을 풀고 그 위치를 알려 주세요. AI가 목적만으로 추정할 수 없는 필수 자료는 추가로 요청할 수 있습니다.

### Codex

```text
스킬 레포: https://github.com/minstar21/minstar-skills
작업 목적: [여기에 원하는 업무와 결과물을 한 줄로 작성]

현재 열린 프로젝트에서 작업하세요. 레포 README와 기존 프로젝트 지침을 확인하고 목적에 필요한 최소 스킬만 골라 본문을 읽은 뒤 실제 업무를 끝내세요. 기존 지침으로 충분하면 추가 스킬을 생략하세요.
현재 대화에서 본문 읽기로 충분하면 설치하지 마세요. 반복 사용을 위한 설치가 필요하면 --runtime codex로 프로젝트 .agents/skills에만 미리보기 후 적용하고 기존 수정본을 보존하세요.
원자료와 다른 프로젝트를 보존하고 요청한 결과물만 작성하세요. 자료에 없는 값은 만들지 말고 빠진 필수 자료만 질문하세요. 예제 실습·불필요한 스크립트·추가 보고서·Actions는 실행하지 마세요. 변경 내용과 확인 범위는 전달 메시지에 짧게 적으세요.
```

### Gemini

```text
스킬 레포: https://github.com/minstar21/minstar-skills
작업 목적: [여기에 원하는 업무와 결과물을 한 줄로 작성]

현재 열린 프로젝트의 지침과 레포 README를 확인하세요. 목적에 필요한 최소 스킬을 스스로 골라 본문을 읽고 실제 자료로 결과물을 작성하세요. 기존 지침으로 충분하면 추가 스킬을 생략하세요.
현재 대화의 본문 읽기로 충분하면 설치하지 마세요. 반복 사용을 위한 설치가 필요하면 --runtime gemini로 프로젝트 .agents/skills에만 미리보기 후 적용하고 기존 수정본을 보존하세요.
원자료와 다른 프로젝트를 보존하세요. 확인되지 않은 수치·담당자·기한을 만들지 말고 빠진 필수 자료만 질문하세요. 불필요한 예제 실습·스크립트·추가 문서·Actions는 실행하지 마세요. 변경 내용과 확인 범위는 전달 메시지에 짧게 적으세요.
```

### Claude Code

```text
스킬 레포: https://github.com/minstar21/minstar-skills
작업 목적: [여기에 원하는 업무와 결과물을 한 줄로 작성]

현재 열린 프로젝트의 지침과 레포 README를 읽고 실제 업무에 필요한 최소 스킬만 선택해 사용하세요. 기존 지침으로 충분하면 추가 스킬을 생략하세요.
현재 대화에서 본문 읽기로 충분하면 설치하지 마세요. 반복 사용을 위한 설치가 필요하면 --runtime claude로 프로젝트 .claude/skills에만 미리보기 후 적용하고 기존 수정본을 보존하세요.
목적에 맞는 결과물까지 완성하세요. 원자료·다른 프로젝트는 보존하고 자료에 없는 값은 만들지 마세요. 빠진 필수 자료만 질문하고 요청하지 않은 기능·예제 실습·스크립트·추가 산출물·Actions는 실행하지 마세요. 변경 내용과 확인 범위는 전달 메시지에 짧게 적으세요.
```

설치 명령은 압축을 푼 폴더의 `library`에서 실행합니다. 폴더 밖 접근이 제한되면 첫 미리보기부터 허용된 프로젝트 안의 경로를 `--home`으로 지정합니다. 파일 배치 지원과 실제 자동 선택은 구분합니다. Gemini·Claude의 실제 CLI 효과는 미측정이며, 이번 프롬프트 추가로 새 실행 결과를 주장하지 않습니다.

## 바로 시작

1. [minstar-skills-public.zip 받기](https://github.com/minstar21/minstar-skills/releases/latest/download/minstar-skills-public.zip)를 눌러 압축을 한 번 풉니다. `README.md`와 `library` 폴더가 보이면 맞게 푼 것입니다. `minstar-public-snapshot-original.zip`은 과거 기록 보존용이므로 첫 사용에는 받지 않아도 됩니다. GitHub의 **Code → Download ZIP**으로 받아도 같은 `library` 폴더를 사용합니다.
2. 아래 목록에서 현재 업무에 필요한 스킬 하나를 엽니다. 이미 목적과 자료가 있으면 예제 실습을 거치지 않습니다.
3. AI에게 다음과 같이 요청합니다. 대괄호는 실제 경로와 목적에 맞게 바꿉니다.

> 작업 폴더는 [프로젝트 경로]입니다. [Minstar 폴더]/library/skills/[선택한 스킬]/SKILL.md를 읽고, [자료]로 [목적]에 맞는 [결과 파일]을 작성하세요. 원자료와 정상 문장은 보존하고, 자료에 없는 값·담당자·기한은 만들지 마세요. 요청한 결과물을 작성하고, 검증 범위는 전달 메시지에 짧게 적으세요. 다른 프로젝트는 변경하지 마세요.

고르기 어렵다면 스킬명을 정하지 않고 다음처럼 요청해도 됩니다.

> [Minstar 폴더]/README.md의 업무 목록에서 [내 목적]과 [자료]에 필요한 스킬만 골라 본문을 읽고 [결과 파일]을 작성하세요. 이미 있는 지침으로 충분하면 추가 스킬을 생략하세요. 원자료와 다른 프로젝트는 보존하세요. 다음 업무에도 계속 쓸 지침을 프로젝트에 설치할지는 제가 요청한 범위에 따라 정하세요.

스킬을 직접 읽는 방식은 현재 대화에서 바로 쓸 수 있습니다. 다음 대화에서도 프로젝트에 두려면 아래 설치를 사용합니다. 설치가 모델의 자동 선택을 보장하지 않으므로, 첫 작업에서는 선택한 본문을 읽도록 요청하세요.

## 프로젝트 설치

**아래 명령은 압축을 푼 폴더의 `library` 안에서 실행합니다.** Python 도구는 Windows x64·Python 3.12.12에서 확인했습니다. 별도 Python 패키지나 유료 API가 필요하지 않으며, AI 호스트 이용 비용은 각 서비스 정책을 따릅니다.

예: 연구자료 검토를 위해 `minstar-research-review` 하나를 설치합니다. `PROJECT_PATH`를 실제 프로젝트 폴더로 바꿉니다.

```text
python -X utf8 -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "PROJECT_PATH"
```

출력의 대상 폴더·변경 목록이 맞으면 아래 적용 명령을 실행합니다. `PROJECT_PATH`는 위와 같은 실제 경로를 사용합니다. 오류가 나면 다음 명령을 실행하지 않습니다.

```text
python -X utf8 -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "PROJECT_PATH" --apply
python -X utf8 -B scripts/manage.py status --runtime codex --scope project --project "PROJECT_PATH"
```

상태 출력의 파일이 `ok`인지 확인합니다. AI에게 설치 출력의 `read_after_install` 경로를 읽고 원래 과제를 이어가도록 요청하세요. 설치는 Python 실행이며, 보고서 작성은 AI 대화에서 진행합니다. [폴더 예시·순서·오류 해결](docs/getting-started.md)

| 호스트 | 설치 옵션 | 프로젝트 경로 |
|---|---|---|
| Codex | `--runtime codex` | `.agents/skills` |
| Gemini | `--runtime gemini` | `.agents/skills` |
| Claude Code | `--runtime claude` | `.claude/skills` |

Gemini·Claude는 파일 배치 호환 범위이며 실제 CLI 효과는 미측정입니다. 프로젝트 폴더 안에서만 접근하도록 제한된 작업은 첫 미리보기부터 `--home "PROJECT_PATH/TASK_HOME"`을 붙여 사용자 홈의 기존 스킬 대조를 피합니다. 파일 접근 권한은 사용하는 호스트에서 별도로 설정합니다. 일반 작업에서 전역 설치·다른 프로젝트 전파를 자동 수행하지 않습니다.

문서·슬라이드·이미지·영상의 창작 디자인에는 [minstar-visual-design](library/skills/minstar-visual-design/SKILL.md)을 선택합니다. 예: “이 스킬을 읽고 이번 주제에 맞는 구도·색·서체를 직접 정해 제작하세요. 기존 템플릿 반복은 줄이고 내용·수치는 보존하세요.” 이미지·영상 제작 도구는 현재 환경에서 별도로 제공되어야 합니다. 디자인 품질의 개선 효과는 아직 미측정입니다.

[문서·포스터·16초 영상 전후 예제와 독립 평가](examples/visual-design/README.md)를 제공합니다. 색 외의 구도·서체 위계·정보 흐름을 바꾸고, 초기 오류와 수정 결과를 함께 보존했습니다. 로컬 제작 시연이며 생성형 모델의 보편적 개선 효과는 검증하지 않았습니다.

[새 주제의 스킬 미적용·적용 독립 비교](examples/design-controlled/README.md)에 작성자 사후 편집 없는 결과와 한계를 공개했습니다. 디자인·보고 어체 지침을 함께 사용한 1쌍의 비교이며 모든 매체의 개선을 보장하지 않습니다.

[새 주제의 스킬 미적용·적용 독립 비교](examples/design-controlled/README.md)에 작성자 사후 편집 없는 결과와 한계를 공개했습니다. 디자인·보고 어체 지침을 함께 사용한 1쌍의 비교이며 모든 매체의 개선을 보장하지 않습니다.

[0.3.38의 두 새 주제 익명 비교](examples/design-blind038/README.md): 제작자의 제출 후 편집 없이 조건명을 숨겨 평가하고 판정 고정 후 매핑을 공개했습니다. 천문 문서·두 포스터·수선 영상은 적용 우세, 천문 영상은 동률, 수선 문서는 미적용 우세였습니다. 수선 적용 문서의 집단 연결 오류는 원본에 보존하고 건수만으로 집단을 연결하지 않도록 지침을 보완했습니다. 명사구 제목은 동률이며 모든 작업의 개선을 뜻하지 않습니다.

[0.3.39 집단 연결 익명 비교](examples/group-link039/README.md)에서는 양 조건 모두 오류 수정·정상 관계·명사구 제목 보존에 성공했습니다. 적용안은 업무 설명이 반복돼 미적용안이 근소 우세했습니다. 원본과 익명 판정을 보존하고 보고 어체의 반복 설명 기준만 보완했습니다.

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

## 선택 실습과 검증 기록

수치 검산 도구가 필요하면 [현재 배포본의 검산 실습](docs/getting-started.md#선택-검산-실습)을 따라갑니다. **압축은 한 번만 풀고 `library`에서 명령을 실행**합니다. 실습에 쓰는 합성 자료와 기대 종료 코드는 자기 업무의 정답을 대신하지 않습니다. [도구 시작 화면](library/START.html)은 내려받은 파일을 브라우저에서 엽니다.

- 기반 판본: `skills-v0.3.35`, 공개 후보: `snapshot-v0.1.9`.
- 가림 후 새 환경에서 설치→오류 진단→보고서 사본 수정→재검산을 한 번 확인했습니다. 잘못된 분모 `7건 중 2건`을 원자료의 유효 5건에 맞춰 `5건 중 2건(40.00%)`으로 고친 뒤 통과했습니다.
- [가림·권리 검토](snapshot/PUBLIC-REVIEW.md), [감사 기록](snapshot/AUDIT.json), [설치·재검산 기록](verification/post-redaction-lifecycle.json)을 보존했습니다.
- AI 대리 점검 결과와 실제 사람의 업무 개선은 구분합니다. 쉬운 과제 비교에서는 추가 정확도 효과가 관측되지 않았습니다. 보편적인 시간·토큰 절감, 모든 모델의 자동 호출, 모든 보고서 형식 지원은 검증되지 않았습니다.

[새 연구·행정 자료의 첫 사용 대리 점검](verification/first-use019/README.md): 두 AI가 필요한 스킬 1개씩 골라 자기 자료로 문서 한 편씩을 작성했습니다. 원자료는 보존됐고 예제 우회·추가 업무 파일은 없었습니다. 행정 본문에 섞인 검수 설명과 남은 한계는 평가 기록에 남겼습니다. 실제 사람이나 다른 호스트의 성능 개선을 측정한 결과는 아닙니다.

## 공개본 구성과 문의

`library/`는 현재 사용하는 스킬·도구와 공개용 안내입니다. Python 코드는 유지하고 다운로드·문의·실행 위치 안내와 행정 보고의 출력 범위 지침을 정리했습니다. `snapshot/`과 과거 감사 문서는 보존용 기록입니다. 그 안의 비공개 상태·승인 전 조건은 당시 기록이며 현재 사용 조건이 아닙니다. 현재 문의 경로는 **이 README와 SECURITY.md**를 따릅니다. 과거 기록의 `false` 값을 사후 변경하지 않았습니다. [해시·공개 변경 범위](PUBLICATION.md)

일반 오류·사용 질문·문서 개선은 [Issues](https://github.com/minstar21/minstar-skills/issues)에 올려 주세요. 인증정보·개인정보·기관 내부자료는 첨부하지 마세요. 보안 취약점은 [비공개 제보 양식](https://github.com/minstar21/minstar-skills/security/advisories/new)을 사용합니다. Actions는 비활성화하며, 원본 저장소와 과거 Git 이력은 비공개로 보존합니다.

[MIT 라이선스](LICENSE) · [외부 자료 고지](NOTICE.md)
