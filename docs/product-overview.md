# 기능·개발 구조·사용법

Minstar Skills는 연구·행정·데이터·코드·디자인 업무에 필요한 지침을 골라 AI에게 읽히는 공개 라이브러리다. 로컬 설치기와 지원 입력의 수치 검사기도 포함한다. 사용자가 선택한 AI 호스트의 도구·권한 안에서 동작한다.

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

## 처리 흐름

```mermaid
flowchart LR
    A[목적·원자료·원하는 결과] --> B[기존 프로젝트 지침 확인]
    B --> C[부족한 절차의 스킬만 선택]
    C --> D[본문 직접 읽기]
    C --> E[반복 사용 시 프로젝트 설치]
    E --> D
    D --> F[실제 자료 처리·결과 작성]
    F --> G[원자료와 결과 대조]
    G --> H[요청한 파일과 짧은 전달 메시지]
```

같은 프로젝트의 다음 업무는 설치된 파일을 다시 읽어 사용한다. 새 스킬 설치나 다른 프로젝트 전파는 일반 업무 중 자동으로 수행하지 않는다.

## 개발 명세

| 구성 | 위치·동작 |
|---|---|
| 스킬 원본 | library/skills/*/SKILL.md와 조건별 references·선택 assets |
| 선택 목록 | library/profiles/*.json, catalog/tasks.json. choose는 고정 후보를 출력하며 모델처럼 업무를 추론하지 않음 |
| 설치기 | library/scripts/manage.py. 기본 미리보기, --apply로 쓰기, status/update/uninstall, 사용자 수정·충돌 보호 |
| 설치 위치 | Codex/Gemini .agents/skills, Claude .claude/skills. 프로젝트/사용자 범위 선택 |
| 연결 지침 | library/templates. 기존 지침 보존과 미리보기, 명시적 옵션으로 사용 |
| 입력 확인 | check_input.py. ready는 지원 입력 확인이며 보고서 검산 완료가 아님 |
| CSV 연결 | csv_setup.py와 START.html. 사용자가 열 의미·대상·결과 상태·분모를 확인해 매핑 |
| 보고 검사 | report_check.py와 research/data_report 계열 모듈. 지정 CSV·JSON·표·차트 산식 검사 |
| 배포 | RELEASE.json의 파일 해시와 루트 SHA256SUMS. source_commit_kind가 기반 커밋 의미를 설명하며 실제 공개 판본은 태그·ZIP 해시로 확인 |
| 근거 | verification/·examples/의 해당 당시 원본과 판정. snapshot/은 가림된 과거 기록 |

설치기는 Python 표준 라이브러리를 사용한다. 유지관리 실행 기준은 Windows x64·Python 3.12.12다. 그림·PDF·영상 예제 재생성에는 예제에서 지정한 추가 로컬 도구와 글꼴이 필요하다. 이미지 생성 엔진·영상 편집기·유료 모델 API를 함께 설치하지 않는다. 파일 경로 보호는 관리 대상의 범위이며 AI 전체의 파일 접근을 차단하는 OS 샌드박스를 제공하지 않는다.

## 새 프로젝트에서 사용

1. [최신 ZIP](https://github.com/minstar21/minstar-skills/releases/latest)을 한 번 압축 해제한다.
2. AI에서 실제 프로젝트를 열고 [도구별 시작 프롬프트](../README.md#도구별-시작-프롬프트)의 작업 목적만 바꾼다.
3. 현재 대화만으로 충분하면 선택 본문을 직접 읽힌다. 반복 사용할 때만 library에서 다음 명령을 실행한다.

```text
python -X utf8 -B scripts/manage.py install --skills minstar-project-report --runtime codex --scope project --project "PROJECT_PATH"
```

실제 경로로 바꾸고 미리보기의 대상·충돌을 확인한다. 맞으면 같은 명령 끝에 --apply를 붙인다. 오류가 나면 중단한다. 성공하면 다음 상태 확인 후 read_after_install 경로를 AI에 알려 실제 업무를 이어간다.

```text
python -X utf8 -B scripts/manage.py status --runtime codex --scope project --project "PROJECT_PATH"
```

Gemini는 --runtime gemini, Claude는 --runtime claude로 바꾼다. 폴더 밖 접근이 제한되면 첫 미리보기부터 허용 프로젝트 안 경로를 --home으로 지정하고 이후 명령에도 유지한다. 설치만으로 자동 선택을 보장하지 않으므로 필요하면 본문을 직접 지정한다. [세부 안내](getting-started.md) · [갱신·제거](../library/docs/choose-skills.md)

## 수치 검사 사용

자기 자료가 지원 형식이면 START.html 또는 [입력 안내](../library/docs/input-compatibility.md)에서 연결한다. 보고 검사 종료 0은 해당 지원 검사를 통과, 1은 진단된 불일치, 2는 입력·실행·미지원 진단을 뜻한다. 원자료·집단 정의·분모는 사용자가 확인하며 지원되지 않는 보고서를 통과시키려고 데모 구조로 바꾸지 않는다. 수정본만 고치고 정상 문장과 원자료를 보존한다.

## 검증과 유지관리

[평가 색인](evaluation-summary.md)에 미적용과 동률·열세인 결과도 보존했다. 보고 지침은 자연어이므로 준수와 효용이 항상 보장되지 않는다. 실제 사용 중 재현된 오류를 최소 입력과 함께 접수하고 관련 범위만 수정한다. 매 업무에 새 벤치마크·검사표·별도 보고서를 강제하지 않는다. Gemini·Claude 네이티브 CLI 효과, 보편적 시간·토큰 절감, 모든 문서 형식은 미확인 범위다.

일반 문의는 [Issues](https://github.com/minstar21/minstar-skills/issues), 취약점은 [비공개 제보](https://github.com/minstar21/minstar-skills/security/advisories/new)로 받는다. 실제 개인정보·기관 원문·인증정보를 공개 예제에 넣지 않는다. 원본 저장소·Git 이력은 비공개로 유지하고 Actions는 비활성화한다.
