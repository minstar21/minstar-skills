# 호스트 지원과 실제 검증 범위

설치기는 7개 프로필에서 업무별 스킬 11개를 선택해 각 도구의 로컬 경로에 복사한다. 같은 스킬을 선택하면 세 도구에 동일한 본문·참조·스크립트가 설치된다. 아래 표의 지침 파일은 설치 시 `--guidance`로 도구를 지정하면 추가된다.

[적극 유지하는 범위·실행한 Python/호스트 버전](support.md)을 기준으로 읽는다. 2026-11-26 평가에서는 실제 Gemini·Claude CLI 동작을 향후 항목으로 분리해 점수에서 제외한다. 기존 파일 경로·동일성 검사는 유지하며 해당 프로그램의 인증·실행을 재시도하지 않는다.

## 제품·계정 상태

기준일: 2026-12-14. Google 공식 안내에 따르면 개인 무료·Google AI Pro/Ultra 계정의 Gemini CLI 서비스와 Google 로그인 접근은 2026-06-18 종료됐으며 Antigravity로 이전할 수 있다. Standard·Enterprise는 별도 일정이다. Gemini 모델과 모든 API 접근의 종료를 뜻하지 않는다. [공식 계정별 안내](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals?hl=en)

| 호스트 | 파일·문서 확인 | 실제 실행·활성화 |
|---|---|---|
| Codex | 프로젝트·사용자 파일 배치 회귀 검사 | Codex-hosted 합성 AI 작업. 현재 판본 네이티브 암묵적 활성화는 미측정 |
| Gemini CLI | 기존 `--runtime gemini` 공유 파일 배치 검사 | 인증 부족으로 미측정. 개인 계정의 종료 상태는 위 안내를 따름 |
| Antigravity | 공식 문서의 프로젝트 `.agents/skills/`, `GEMINI.md`·`AGENTS.md` 설명과 대조 | 설치·인증·네이티브 발견·활성화 미실행. 기존 Gemini 검사 결과와 구분 |
| Claude Code | 파일 배치·manifest 회귀 검사 | 현재 환경의 실제 모델 CLI·네이티브 설치·활성화 미측정 |

기존 `gemini` 설치 옵션은 공유 경로 별칭으로 유지한다. Antigravity 전용 옵션이나 실행 지원 인증을 새로 제공하지 않는다. 아래 과거 설치·실행 표는 해당 판본의 증거이며 현재 계정 접근 가능 여부와 구분한다. 파일 설치 성공을 모델의 발견·선택·작업 품질로 확대하지 않는다. [Antigravity 이전 안내](https://antigravity.google/docs/cli/gcli-migration/)

## 기존 확인 기록

| 범위 | Codex | Gemini CLI | Claude Code |
|---|---|---|---|
| 설치 경로·동일 파일·지침 연결 | 임시 폴더 회귀 검사 | 임시 폴더 회귀 검사 | 임시 폴더 회귀 검사 |
| 실제 모델의 설치→수정→보고 비교 | 합성 과제 10회 ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records)), 단일 모델 | 인증 부족으로 미측정 | 미측정 |
| 현재 판본의 네이티브 암묵적 활성화 | 미측정. 과거 제한된 시험 ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records))은 해당 기록의 범위로 보존 | 미측정 | 미측정 |
| 네이티브 플러그인 관리 | 7개 카탈로그·스킬 메타데이터, 임시 홈의 데이터 캐시 설치·CSV·제거 | 기존 복사 설치 사용 | manifest·파일 검사, 네이티브 미실행 |
| 실제 사람의 업무 효과 | 미측정 | 미측정 | 미측정 |

설치 호환성과 작업 효과를 따로 읽는다. CLI 업데이트 후에는 해당 버전에서 발견 경로와 연결 파일을 다시 확인한다. Antigravity 공식 문서의 경로 정합은 실제 실행 검증을 대신하지 않는다. 플러그인 빌더 ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records))는 OpenAI portable/Codex 호환 manifest와 Claude manifest·로컬 카탈로그를 생성한다. Codex CLI 0.171.0-alpha.13.2에서 네이티브 읽기·임시 캐시 설치·enabled 상태·실행·제거를 확인했다. 모델 세션이 스킬을 골라 적용하는 동작은 별도다. Gemini는 기존 복사 설치를 사용하고 당시 Claude 실행은 확인하지 않았다. 웹앱·클라우드의 실제 적용은 추가 확인이 필요하다.

| 도구 | 사용자 지침 | 프로젝트 지침 | 스킬 경로 | 설치 옵션 |
|---|---|---|---|---|
| Codex | ~/.codex/AGENTS.md | AGENTS.md | ~/.agents/skills 또는 .agents/skills | --runtime codex |
| Gemini CLI | ~/.gemini/GEMINI.md | GEMINI.md → AGENTS.md | ~/.agents/skills 또는 .agents/skills | --runtime gemini |
| Claude Code | ~/.claude/CLAUDE.md | CLAUDE.md → AGENTS.md | ~/.claude/skills 또는 .claude/skills | --runtime claude |

Codex·Gemini의 이름은 기존 shared 런타임의 별칭이다. Gemini 공식 문서는 .agents/skills를 .gemini/skills의 호환 별칭으로 설명한다. 동일 계층의 별칭 우선순위도 있으므로 같은 스킬을 두 경로에 중복 배포하지 않는다. Claude Code는 전용 경로에 같은 원본을 복사한다. agents/openai.yaml은 표시 메타데이터로만 취급한다.

공통 SKILL에 `activate_skill`이나 다른 호스트 전용 명령을 필수로 넣지 않는다. 실제 호출·승인 도구는 호스트가 제공하는 경우에만 사용한다. [Codex 공식 안내](https://learn.chatgpt.com/docs/build-skills) · [Claude 공식 안내](https://code.claude.com/docs/en/skills)

## 설치와 보존

새 Gemini·Claude 프로젝트에 공통 AGENTS.md가 없으면 연결 파일과 함께 미리보기에 포함한다. 기존 공통 파일은 그대로 가져오며, 관리 파일의 사용자 수정·충돌은 기존 보존 절차를 따른다. 기존 지침이 충분하면 추가 설치를 생략한다. 부족한 절차에 필요한 정확한 스킬 이름을 `install --skills 이름`으로 선택하며 `choose`는 이름이 미정일 때만 사용한다. 설치는 미리보기 후 --apply로 수행한다. 과제 폴더만 허용됐으면 그 안의 빈 홈을 `--home "TASK_HOME"`으로 첫 install 미리보기부터 지정하고 상태·갱신·제거에도 같은 값을 유지한다. 생략하면 기존 사용자 스킬 파일을 해시 대조할 수 있다. choose는 --home을 받지 않는다. 개인 홈·서버·다른 프로젝트에 이번 변경을 자동 전파하지 않는다.

스킬 호출 문법에 의존하지 않고 자연어로 해당 스킬 사용을 요청할 수 있게 본문을 구성한다. 질문 도구가 없으면 짧은 텍스트 질문을 쓰고, 독립 에이전트가 없으면 가능한 점검을 수행한 뒤 검증 수준을 밝힌다. Docs·Slides 생성은 각 환경의 실제 연결·권한을 확인한다. 연결이 없으면 가능한 편집 원본을 제공하며 원격 생성 완료를 주장하지 않는다.

## 검증

런타임 회귀 테스트는 각 프로필을 Codex·Gemini CLI·Claude Code용 임시 프로젝트에 각각 설치한다. 선택한 스킬 목록, 본문·참조·스크립트의 바이트, 프로필별 `AGENTS.md`, Gemini·Claude의 공통 파일 연결을 비교한다. 사용자 지침 경로는 임시 홈에서 검사한다.

저장소 루트에서 다음 명령으로 검사할 수 있다.

```text
python -B tests/run_release_checks.py --source-only --output ../minstar-source-receipt.json
python scripts/manage.py validate
node --test examples/unit-audit/check.test.js
```

마지막 명령은 연구·행정 예제의 분모와 원본 행을 대조하는 자바스크립트 계산을 검사한다. 실제 브라우저 조작, 각 CLI에서의 스킬 자동 호출, 모델 응답 품질은 별도 실행이 필요하다.

이 설치기의 대상은 로컬 CLI 작업 환경이다. Gemini 웹앱·Claude 웹앱·Cowork·클라우드 세션에 같은 로컬 파일이 자동 적용된다고 표현하지 않는다.

## 공식 근거

- [Gemini Agent Skills: 위치와 aliases](https://geminicli.com/docs/cli/skills/)
- [Gemini GEMINI.md: 전역·프로젝트와 import](https://geminicli.com/docs/cli/gemini-md/)
- [Claude Code Skills: 개인·프로젝트 위치와 표준](https://code.claude.com/docs/en/skills)
- [Claude Code Memory: 공통 파일 import](https://code.claude.com/docs/en/memory)

## 선택 실패 시 사용 경로

네이티브 자동 활성화가 확인되지 않은 환경에서도 설치된 지침을 명시적으로 읽어 쓸 수 있다. 필요한 절차가 빠졌는데 모델이 스킬을 선택하지 않으면, 자연어로 설치된 스킬 이름과 현재 검토할 범위를 지정한다. 설치 요청이 없는 프로젝트에 자동 설치하거나 전체 라이브러리를 강제 로드하지 않는다. 작은 계산·오타처럼 기준이 충분한 작업은 그대로 수행한다.

| 관측 단계 | 필요한 증거 | 확인할 수 있는 범위 |
|---|---|---|
| 발견 | 해당 host의 목록·카탈로그 | 후보로 노출됨 |
| 선택 | 실제 선택 기록 | 어떤 절차를 골랐는지 |
| 읽기 | 해당 경로와 본문이 도구 출력에 나타남 | 본문 접근. 부분 출력·이름만으로 전체 읽기를 판정하지 않음 |
| 적용 | 원자료와 최종 결과·diff·검산 | 해당 과제에서 절차가 지켜졌는지 |
| 네이티브 암묵적 활성화 | 스킬을 지정하지 않은 요청과 해당 런타임의 실제 이벤트 | 해당 host·판본·모델에서의 활성화. 수동 파일 읽기와 별도 |

최근 Codex-hosted 파일 작업은 선택·읽기·결과를 함께 관측한 범위다. 현재 판본의 실제 CLI 암묵적 활성화나 Gemini·Claude의 성과로 옮겨 세지 않는다. 인증이 없거나 실행이 차단된 CLI는 재시도하지 않는다. 새 모델·host를 지원할 때 해당 단계의 증거만 추가하며, 공통 파일 설치 성공으로 성과 표를 채우지 않는다.
