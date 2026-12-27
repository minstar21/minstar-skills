# 기능·개발 구조·사용법

Minstar Skills는 연구·행정 보고서의 수치를 원자료와 대조하는 로컬 도구와 AI 작업 지침을 제공한다. 검산은 Python 표준 라이브러리로 실행한다. AI를 쓸 때는 허용된 자료와 필요한 지침만 연다.

## 주요 기능

| 스킬 | 맡는 업무 |
|---|---|
| minstar-clarify-intent | 결과를 바꾸는 요청의 모호함 정리 |
| minstar-task-focus | 목표·완료 조건·변경 범위 유지 |
| minstar-project-report | 결과·근거·다음 작업 설명과 인수인계 |
| minstar-research-review | 문헌·가설·비교 설계·결과 해석 검토 |
| minstar-data-prepare | 입력 형식·결측·키·중복·병합 등 전처리 |
| minstar-data-analysis | 집계·분모·계산·보고 수치 대조 |
| minstar-data-visualization | 수치 차트의 축·라벨·시각 인코딩 |
| minstar-visual-design | 문서·이미지·영상의 구도·서체·색·시각적 흐름 |
| minstar-code-review | 과잉 코드·추상화·산출물과 정리 후보 검토 |
| minstar-code-edit | 허용된 코드 수정과 관련 동작 확인 |
| minstar-admin-report | 기관 서식·실적·예산·담당·승인 상태의 보고 |
| minstar-skill-update | 대화 교정의 변경·철회와 프로젝트/공통 범위 관리 |

필요한 것만 읽으며 모든 스킬을 선행 설치하지 않는다. 8개 프로필은 core/research/administration/data/software/audits/maintainer/design 선택 묶음이다. 프로필 전체도 필수는 아니다.

## 첫 검산의 완료 기준

공개 기준판 `skills-v0.3.42`와 main `f5d5d47`의 425개 파일을 비교했다. 다음은 변경 전 관찰과 이번 검토 기준이다.

| 막힌 지점 | 완료 기준 |
|---|---|
| 검산 안내의 ZIP 루트에는 scripts가 없고 시작 화면은 설치부터 표시 | 한 번 푼 `library/`에서 원장과 보고서 사본을 바로 확인 |
| 예제 매핑을 제공받아 처음부터 자기 열을 연결하거나 다음 회차를 검산하기 어려움 | 직접 지정한 매핑으로 분모 오류 확인 → 사본 한 곳 수정 → 재검산 → 다른 원장의 정상 두 문단 보존 |
| START의 두 목록 중 화면이 읽는 7개 목록에 design 누락 | 실제 표시 목록 하나를 설치기가 읽은 8개 분류와 대조 |
| 재사용 화면에서 저장 설정을 읽는 중 이전 명령이 남고 파일 해석 설정도 변경 가능 | 매핑 교체 즉시 승인 해제, 읽기 실패 시 이전 명령 사용 차단, 열·범위 확인 후에만 명령 표시 |
| 기존 ZIP 압축 데이터 중 snapshot 약 11.85 MB, 과거 디자인 예제 약 6.42 MB | 동일한 실행 파일·실습·고지를 갖춘 작은 시작본과 모든 과거 근거가 담긴 전체본 대조 |

## 처리 흐름

```mermaid
flowchart TD
 A[원자료와 보고서 초안] --> B{검산 범위}
 B -->|집단별 판정 CSV| C[열과 대상 및 유효 판정 지정]
 B -->|전후 연구 JSON| D[연구계획의 방법 순서와 집단 대조]
 C --> E[보고서 사본 검산]
 D --> E
 E -->|불일치| F[원자료 대조 후 해당 부분만 수정]
 F --> E
 B -->|그 밖의 자료| G[원자료에서 해당 주장 직접 검산]
 E -->|미지원 구절| G
 E -->|일치| H[정상 내용과 검사 범위 확인]
 H --> I[새 회차의 의미와 대상 재확인]
```

[직접 검산·한 번 읽기·반복 설치](../README.md#바로-시작) 중 하나를 고른다. AI로 검산할 때도 같은 순서로 필요한 본문만 읽는다. 설치 여부는 다음 업무에서 지침을 쓸 범위에 따라 정한다.

## 개발 명세

| 구성 | 위치·동작 |
|---|---|
| 스킬 원본 | library/skills/*/SKILL.md와 조건별 references·선택 assets |
| 선택 목록 | library/profiles/*.json, catalog/tasks.json. choose는 고정 후보를 출력하며 모델처럼 업무를 추론하지 않음 |
| 설치기 | library/scripts/manage.py. 기본 미리보기, --apply로 쓰기, status, install --update, uninstall, 사용자 수정·충돌 보호 |
| 설치 위치 | Codex/Gemini .agents/skills, Claude .claude/skills. 프로젝트/사용자 범위 선택 |
| 연결 지침 | library/templates. 기존 지침 보존과 미리보기, 명시적 옵션으로 사용 |
| 입력 확인 | check_input.py. ready는 지원 입력 확인이며 보고서 검산 완료가 아님 |
| CSV 연결 | csv_setup.py와 START.html. 사용자가 열 의미·대상·결과 상태·분모를 확인해 매핑 |
| 보고 검사 | report_check.py와 research/data_report 계열 모듈. 지정 CSV·JSON·표·차트 산식 검사 |
| 배포 | RELEASE.json의 파일 해시와 루트 SHA256SUMS. source_commit_kind가 기반 커밋 의미를 설명하며 실제 공개 판본은 태그·ZIP 해시로 확인 |
| 근거 | verification/·examples/의 해당 당시 원본과 판정. snapshot/은 가림된 과거 기록 |

설치기는 Python 표준 라이브러리를 사용한다. 유지관리 실행 기준은 Windows x64·Python 3.12.12다. 그림·PDF·영상 예제 재생성에는 예제에서 지정한 추가 로컬 도구와 글꼴이 필요하다. 이미지 생성 엔진·영상 편집기·유료 모델 API를 함께 설치하지 않는다. 파일 경로 보호는 관리 대상의 범위이며 AI 전체의 파일 접근을 차단하는 OS 샌드박스를 제공하지 않는다.

## 설계 근거와 적용 범위

- [Superpowers README · The Basic Workflow / Installation](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md#the-basic-workflow)는 개발 단계별 진입점과 마지막 검증을 연결한다. [v7.1.0 · Brainstorming, Diagnosing Superpowers](https://github.com/obra/superpowers/releases/tag/v7.1.0)는 작은 변경의 절차를 줄이고 진단 자료의 노출을 점검한다. Minstar에서는 입력 선택, 사본 교정, 같은 명령 재실행, 실패별 복구, 합성 사례 제보로 옮겼다. 한 셀 검산에 설계 승인·Git 작업트리·TDD·별도 에이전트를 요구하면 보고 담당자가 개발 환경과 승인 대기를 추가로 떠안는다. 이 절차는 코드 변경 위험에 따라 선택한다.
- [Agent Skills 명세 · Progressive disclosure](https://agentskills.io/specification#progressive-disclosure)와 [원문 판본 83021e2](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/specification.mdx#progressive-disclosure)를 따라 이름·설명으로 좁히고 필요한 본문과 해당 참조만 연다. 설치기와 화면은 후보만 제시한다.
- [Codex](https://developers.openai.com/codex/skills/)는 저장소의 `.agents/skills`에서 명시 호출과 모델 선택을 지원한다. [Gemini CLI](https://geminicli.com/docs/cli/skills/)는 같은 경로를 별칭으로 탐색하고 설명에 맞으면 `activate_skill`로 활성화한다. [Claude Code](https://code.claude.com/docs/en/skills)는 `.claude/skills`에서 직접 호출과 설정에 따른 자동 선택을 지원한다. 각 문서의 동작과 실제 [파일 배치 확인 범위](../library/docs/support.md)를 구분한다. 이번 작업에서는 호스트를 실행하지 않았다. 마켓플레이스 등록은 실제 호스트별 설치·갱신·제거 및 등록 권한 확인 뒤 검토한다.

## 발견부터 재사용까지

GitHub 6,000스타는 인지도 목표다. 업무 성공 기준은 자기 원장으로 오류를 바로잡고, 다음 회차의 대상과 상태를 다시 확인해 같은 도구로 끝내는 것이다.

| 단계 | 한 사용자의 행동 | 확인 가능한 근거 |
|---|---|---|
| 발견 | 한영 README의 오류 전후를 보고 ZIP 선택 | 스타와 자산별 다운로드 횟수 |
| 첫 성공 | 원장에 맞춰 연결하고 사본에서 한 문장 교정 | 지원 범위와 재검산 결과가 있는 자발적 제보 |
| 재사용 | 두 번째 원장에 집단·판정 정의가 같은지 확인 후 검산 | 다른 회차와 매핑 유지·교체 이유를 적은 사례 |
| 추천 | 합성 예제와 해결 과정을 동료에게 공유 | 공개 피드백·사례 링크 |

공개 후 연구 재현성 모임에는 영어 QC 예제, 국내 공공데이터 분석 모임에는 한글 행정 예제를 소개하고 처음 막힌 단계와 재사용 여부를 묻는다. 실제 자료는 받지 않는다. 다운로드 중복·자동 수집과 자발적 제보의 편향이 있어 텔레메트리 없이 활성률·전환율을 계산하지 않는다.

## 검증과 유지관리

[평가 색인](evaluation-summary.md)에 미적용과 동률·열세인 결과도 보존했다. 보고 지침은 자연어이므로 준수와 효용이 항상 보장되지 않는다. 실제 사용 중 재현된 오류를 최소 입력과 함께 접수하고 관련 범위만 수정한다. 매 업무에 새 벤치마크·검사표·별도 보고서를 강제하지 않는다. Gemini·Claude 네이티브 CLI 효과, 보편적 시간·토큰 절감, 모든 문서 형식은 미확인 범위다.

일반 문의는 [Issues](https://github.com/minstar21/minstar-skills/issues), 취약점은 [비공개 제보](https://github.com/minstar21/minstar-skills/security/advisories/new)로 받는다. 실제 개인정보·기관 원문·인증정보를 공개 예제에 넣지 않는다. 원본 저장소·Git 이력은 비공개로 유지하고 Actions는 비활성화한다.

[배포 점검](../PUBLICATION.md#release-checklist) · [한영 사용 안내](getting-started.md)
