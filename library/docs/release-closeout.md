> **과거 검토 기록 / Historical audit.** 이 문서의 비공개 상태·공개 전 조건은 당시 기록입니다. 현재 다운로드·지원·문의는 [공개 README](../../README.md)와 [SECURITY.md](../../SECURITY.md)를 따릅니다. / Follow the public README and security policy for current use.

# 제품 범위와 개발 마무리

Minstar는 **프로젝트에서 부족한 작업 절차를 골라 연결하는 라이브러리**입니다. 연구·행정·데이터·개발의 확인 절차 11개를 7개 프로필로 제공합니다. 기존 지침으로 충분하면 추가 스킬 없이 실제 작업을 끝냅니다. 유지관리자는 minstar21 한 명이며 현재 비공개 베타입니다.

## 최종 판정

**0.3.34의 지원 범위에서 비공개 베타 개발을 완료한 것으로 판단합니다.** 이후에는 재현 가능한 오류·보안 문제·지원 환경 변경을 유지관리합니다. 새 기능이나 반복 모델 벤치마크를 완료 조건으로 늘리지 않습니다. 이번 문서 마무리판은 같은 기능의 0.3.35이며 스킬·도구·설치 동작을 바꾸지 않습니다.

**English:** Scoped private-beta development is complete on the 0.3.34 functional baseline; 0.3.35 only closes documentation gaps. Public release still requires a working private security-reporting route and owner approval of the current public snapshot, rights and visibility. Native automatic selection, general quality gains and human/time/token benefits remain unmeasured.

| 기준 | 확인한 결과 | 판단 범위 |
|---|---|---|
| 제품·설치 | 11개 스킬·7개 프로필, 미리보기·선택 적용·갱신·제거와 수정본 보존 | 유지관리 기준은 Windows x64 Python 3.12.12. 다른 OS 전체 실행과 실제 모델 호환은 별도 |
| 자기 자료의 첫 작업 | 새 연구·행정 과제 ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records))에서 두 AI가 목적·자료로 본문을 선택하고 요청 문서 두 편 완성 | 실행 판본은 0.3.33이며 0.3.34는 같은 스킬 본문을 유지. 두 합성 과제·동일 호스트 범위 |
| 예제·원본·산출물 | 예제 데이터 우회·필수 누락·추가 업무 산출물이 기록되지 않았고 원본 407개 유지 | 참가자 요약 기록과 현재 파일·해시의 대조. 모든 실제 호출·접근의 완전 추적은 아님 |
| 기능·배포 재현 | 0.3.34 로컬 검사 274건, 실패 0·생략 3. [배포 ZIP](https://github.com/minstar21/minstar-skills/releases/latest)의 197개 파일 해시·151개 진입 링크와 새 offline 설치·검산·제거 확인 | 3종 호스트는 파일 배치 검증. 네이티브 모델 호출 성공으로 해석하지 않음 |
| 추가 효과 | 스킬 미제공과의 이전 비교 ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records))에서 두 조건의 정확도 동률 | 새 자료 두 과제에는 미적용 대조군이 없음. 일반적인 정확도·시간·토큰 개선을 주장하지 않음 |

실용성은 원자료·분모·승인 상태·수정 범위를 확인하는 절차를 반복해서 가져다 쓰고, 지원 형식의 수치를 로컬 도구로 재검산할 수 있다는 데 있습니다. 규칙이 없는 새 프로젝트나 검토·인계 기준을 남겨야 할 업무에 맞습니다. 이미 요청·프로젝트 지침으로 충분한 간단한 계산이나 문장 수정에는 생략하는 편이 낫습니다. 별도 기업용 실행 하네스·권한 통제·호스팅·장기 기억 서비스를 제공하지 않습니다.

### 전체 사용 흐름

| 단계 | 할 일 | 끝나는 기준 |
|---|---|---|
| 받기 | 권한 있는 계정으로 판본 ZIP을 받고 안내·지원 환경 확인 | 필요한 라이브러리 파일에 접근 가능 |
| 목적 전달 | 작업 폴더·자료·결과 파일·변경 범위 전달 | 예제 대신 자기 과제가 정해짐 |
| 절차 연결 | 필요한 본문만 직접 읽거나 요청한 프로젝트에 설치 | 본문을 읽고 실제 업무에 적용. 전체 설치·전역 전파는 기본 절차가 아님 |
| 작성·검토 | 원본을 보존하고 요청한 산출물 작성, 근거·수치·형식 확인 | 요청 항목과 검증 결과가 일치하고 남은 확인이 보임 |
| 다음 작업 | 새 자료·목적을 전달하고 저장된 프로젝트 지침 또는 본문 경로 재제공 | 새 대화가 필요한 지침을 실제로 읽고 바뀐 조건을 확인 |
| 유지관리 | 필요할 때만 같은 설치 범위에서 상태·갱신·선택 제거 | 개인 수정·업무 자료 보존. 관리 파일 삭제로 충돌을 우회하지 않음 |

### 공개 전에 남은 조건

1. 소유자가 실제로 받을 수 있는 비공개 보안 제보 경로를 만들고 수신을 확인합니다. 현재 운영 중인 연락 경로는 없습니다.
2. 공개할 최신 스냅샷·자료·귀속 고지를 확인하고 소유자가 공개 범위·가시성을 승인합니다. 과거 Git 이력과 원본은 비공개 보존하며 과거 감사가 최신 변경분을 자동 승인하지 않습니다.

사람의 이해도·사용 시간과 모든 모델의 동일 성과는 미측정 한계로 남깁니다. 해당 효과를 홍보하지 않는 범위에서 추가 모델 시험을 개발 완료의 필수 조건으로 잡지 않습니다. 기능 사용 가능·공개 승인·상업적 품질 보장은 각각 구분합니다. 현 상태는 범위가 정해진 비공개 베타이며, 유료 서비스의 지원 수준이나 기관 도입 적합성이 검증됐다는 뜻은 아닙니다.

아래 통합 정리·출시별 기록은 당시 범위의 이력입니다. 현재 판정은 이 절과 해당 배포 검증 기록을 기준으로 읽습니다.

## 제품 구조

```mermaid
flowchart LR
  A[목적·자료·변경 범위와 기존 지침] --> B{부족한 절차가 있는가}
  B -->|없음| D[실제 작업]
  B -->|있음| C[필요한 스킬 이름 선택]
  C --> G[필요할 때만 설치 미리보기·적용]
  G --> H[허용된 필요한 본문 읽기]
  H --> D
  D --> E[산출물·근거·실제 검증 보고]
  F[필요한 경우 로컬 검산 도구] --> D
```

| 구분 | 제공 기능 | 유지 범위 |
|---|---|---|
| 핵심 제품 | skills/·profiles/·templates/, 선택·설치·갱신·제거, README·START |11스킬·7프로필과 충돌·사용자 수정본 보존 |
| 선택 도구 | 지원 CSV/연구JSON의 입력 확인·계산·표/문장/차트 검산 |[문서화한 형식과 판정](report-check.md). 임의 문서 전체의 의미나 원자료 진위는 검토자가 확인 |
| 개발 자료 | tests/·evals/·빌드/감사 스크립트 |기능 회귀 검사와 과거 근거 보존. 평가 중개자·채점기·외부 추천 모델 시험은 사용자 설치 구성에 포함하지 않음 |

AI 실행·파일 권한·승인은 사용하는 호스트가 관리합니다. 지침 설치로 파일 접근을 강제 제한하거나 웹앱·서버·다른 프로젝트에 자동 전파하지 않습니다. 작은 작업은 추가 지침 없이 수행할 수 있습니다.

## 이번 통합 정리

| 작업 묶음 | 반영 내용 |
|---|---|
| 제품 범위 |핵심 라이브러리·선택 검산 도구·개발 평가의 지원 범위 구분 |
| 첫 사용 |기존 지침이 충분하면 추가 스킬 없이 작업. 부족한 절차만 이름으로 선택하고 choose·설치는 필요한 경우에만 사용. 설치 후 허용된 read_after_install 본문으로 같은 대화에서 작업. 폴더 한정이면 첫 미리보기부터 --home 지정 |
|11개 스킬 |역할과 생략 조건 전수 검토. 미설치 의도확인 스킬·고정 activate_skill·미포함 검사기를 전제하는 연결 문구 교정. 코드 감사 도구 실행 위치 명시 |
| 코드·파일 |사용처가 연결된 지원 코드 유지. 과거 평가·배포 원본 보존. 재생성 가능한 저장소 내부 Python 캐시만 별도 목록 대조 후 정리 |
| 출시 검사 |고정된 기능 검사 목록과 실패 중단·새 영수증·신뢰 checksum·소스커밋·ZIP 링크 검사를 한 로컬 진입점으로 구성 |
| 독립 검토·배포 |지원 범위의 주요 결함과 안내를 검토. 과거 커밋된 ZIP의 새 환경 설치·첫 검산·제거·다운로드 확인은 해당 릴리스 영수증으로 보존하며 현재 수정본의 검증과 구별 |

스킬 이름·개수와 설치 경로는 유지합니다. 새 사용자 기능·보고서 표현 확장·성능 벤치마크를 추가하지 않습니다. 이 판본 이후에는 지원 기능의 재현 가능한 오류를 유지관리하고, 새 기능 요구는 별도 작업으로 정합니다.

## 고정 로컬 출시 검사

원본 저장소에서 실행합니다. 유지관리 실행 기준은 Windows x64 CPython 3.12.12이며 Python 3.10은 문법 하한입니다. 다른 Python·OS 전체 실행은 미측정입니다. Python 표준 라이브러리와 로컬 Git이 필요합니다. 파일 설치·검산 경로를 검사하며 모델 CLI·인증·네트워크 API를 호출하지 않습니다. unittest 전체 discover에는 실제 네이티브 CLI 검사가 섞여 있으므로 이번 기본 검사로 사용하지 않습니다.

```text
python -B tests/run_release_checks.py --source-only --output ../minstar-source-receipt.json
python -B tests/run_release_checks.py --zip PATH_TO_COMMITTED_ZIP --sha256 TRUSTED_BUILD_SHA256 --output ../minstar-release-receipt.json
```

첫 명령은 소스 사전 확인이며 ZIP 검증 완료를 뜻하지 않습니다. 둘째는 신뢰한 빌드·배포 checksum과 먼저 대조하고, 소스 기능·지침·버전 검사 후 새 offline venv에서11스킬/7프로필을 세 파일 배치에 설치·검산·제거합니다. 커밋 전 수정·추가 파일이 있는 작업 폴더는 ZIP 검사에서 거부하며, 현재 소스 HEAD와 source_commit도 일치해야 합니다. 실패하면 다음 단계로 넘어가지 않고 실패 영수증을 남깁니다. 기존 영수증은 덮어쓰지 않습니다. 예처럼 결과는 체크아웃 밖의 새 경로에 저장해 다음 ZIP 검사에서 미추적 소스 변경으로 잡히지 않게 합니다.

이 검사는 ZIP 안의 신뢰한 설치·검산 코드를 실행합니다. venv는 패키지 환경을 분리하며 OS 파일/네트워크 보안 격리를 제공하지 않습니다. 출처가 불분명한 ZIP에 checksum을 임의로 붙여 실행하지 않습니다. 개인정보·비밀정보 패턴 후보와 제외 범위는 사람이 판정하며 법률·보안 인증으로 쓰지 않습니다.

브라우저 UI는 사전 설치된 승인 도구로 별도 확인합니다. 이번에는 기존 START 선택 화면·CSV 연결 화면·최종 행정 PDF의 검증을 사용하며 모델 시간·토큰·사용자 효용을 새로 비교하지 않습니다. 과거 재생과 선택 렌더러·실제 모델 CLI는 기본 기능 검사에서 제외합니다.

## 이전 실행 기록

다음 수치는 이전 출시에서 보존한 검사 기록입니다. 현재 수정본의 새 결과는 해당 커밋의 새 영수증으로 확인합니다. 통합 소스 사전 검사258개는 실패0·오류0·권한 조건 생략3개였습니다. 별도 표 처리3개, JavaScript 계산13개, 오프라인 CSV 화면15개가 통과했습니다. 기본 목록은32개 기능 모듈과 기존 표 처리3개 메서드로 고정했습니다. 독립 검토에서 발견한 수정 소스/ZIP 불일치 가능성과 실패 영수증 누락을 교정하고8개 게이트 회귀 검사를 통과했습니다. 첫 소스 검사의 ZIP 안내 링크 실패 기록도 보존했습니다. 최종 커밋의261개 기능 검사·새 환경 ZIP·다운로드 확인은 해당 릴리스 영수증에서 실제 결과를 확인합니다.

변경 소스의 인증정보·개인정보 패턴 후보는0건이었고11개 스킬의 MIT 전문과 기존 출처 고지를 유지했습니다. 이력 전체·이미지 속 개인정보·새 외부 라이선스 원문을 다시 전수 조사한 결과로 확대하지 않습니다. 호스트 quick_validate는 PyYAML 미설치로 실행하지 못했으며 저장소 자체 validate와 구분했습니다.

## 완료와 남은 범위

현재 지원 기능의 주요 결함 해소, 사용 안내 일치, 로컬 출시 검사와 배포물 확인, 독립 검토를 개발 종료 기준으로 삼습니다. 검증한 커밋·파일·제외된 검사는 [릴리스](https://github.com/minstar21/minstar-skills)의 release-verification.json과 SHA256SUMS에서 확인합니다. 현재 소스에 대한 검토 결과와 실제 게시 상태를 구분합니다.

남은 범위는 실제 사용자 편익, 모델별 네이티브 자동 선택, Gemini·Claude 실제 CLI, 다른 OS·Python 판본 전체 실행, 임의 문서/스키마의 의미 검증, 기관 실제 서식·승인, 마켓플레이스 등록입니다. 과거 측정 ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records))과 [지원 환경](support.md)을 참고합니다. 공개 전환은 별도 소유자 승인과 [공개 조건](public-readiness.md)을 따릅니다. 실제 비공개 보안 제보 경로는 아직 없으며 공개 전 필수 조건입니다. 비공개 베타 개발 종료를 상업 적합성·무결함·스타 수의 보장으로 표현하지 않습니다.

## English

The product is a selectively installed library of 11 skills in 7 profiles. Check existing project rules first and finish without extra skills when they already supply the needed procedure. Supported CSV/research-JSON checkers are optional task tools; tests, evaluation brokers and historical studies are development records. AI execution and access control belong to the host. Select exact names only for missing procedures; choose is optional when names are unknown. Install only if needed, then read permitted selected bodies and complete the task in the same conversation. For folder-only access, set a task-local --home from the first install preview and retain it for status/update/removal. A new chat is optional.

This closeout fixes documented routing/tool assumptions and unifies current guides without adding features or microbenchmarks. The fixed local gate above runs allowlisted functional checks and, with a trusted ZIP checksum, fresh offline-venv installation/first calculation/removal and archive contracts. Source-only is preflight. Store receipts at new paths outside the checkout, as in the commands above. The source checkout must be clean, and the archive must match the checked source HEAD. No native model CLI or paid model API is called. A venv is not an OS sandbox; only run owned, trusted archives. Browser/print checks use separately approved existing tools. Historical studies remain preserved and excluded from the default gate.

Human benefit, native automatic activation across models, actual Gemini/Claude, complete cross-platform execution, arbitrary document semantics and institutional approval remain unmeasured. Public visibility and marketplace submission require a separate owner decision. A real private security reporting route is still absent and is required before public release. This scope defines private-beta development closeout, not commercial certification or a popularity guarantee.

## 통합 마무리 0.3.22

2026-12-06. 제품 범위는 선택 설치기와 11개 작업 스킬, 지원 형식의 로컬 검산 도구다. 자료 준비·분석·차트·기관 보고·코드 검토 중 현재 지침에 없는 절차만 고르며, 별도 AI 서비스나 자동 전역 전파를 운영하지 않는다.

| 점검 묶음 | 수정·확인 | 남은 범위 |
|---|---|---|
| 선택·설치·복구 | 빈/중복 프로필 거부; 특수문자 경로의 실제 PowerShell 미리보기; 업데이트 오류 시 파일/lock 복원 | 호스트 권한은 별도 설정 |
| 첫 사용·설명 | 소스/지원/ZIP 안내의 조건부 설치·필요한 이름 선택·첫 preview 격리 홈 통일 | native 모델 자동 호출 미측정 |
| 오프라인 배포 | 전체 Markdown 로컬 링크 회귀 검사; 제외된 평가 링크는 소스 URL; 바깥 템플릿은 안쪽 라이브러리에서 제외 | 원격 소스 링크는 읽기 권한 필요 |
| 공개 후보·고지 | 원문 NOTICE와 세 참조 파일 동봉·hash; 인코딩된 개인정보와 JSON 손상 fail-closed | 임의 바이너리/OCR 개인정보 검증 제외 |
| 검증·유지관리 | 고정 로컬 기능 검사·새 offline venv; 재현 회귀; 독립 코드/문서 리뷰 | Actions·새 모델 성과 실험·벤치마크 없음 |
| 공개 준비 | 원본·Git 이력·이전 ZIP 비공개 보존 | 실제 비공개 제보 경로와 소유자 공개 승인 필요 |

수정 전 실패한 프로필/JSON/패키지 링크 회귀를 수정 후 확인한다. 최신 전체 검사 수·생략·다운로드 checksum은 해당 릴리스의 release-verification.json에 기록한다. 과거 수치는 최신 판본 실행으로 바꾸지 않는다. 새 브라우저 화면 검사는 Playwright 모듈 미가용으로 미실행이며 설치·명령·계산 경로 검증과 구별한다.

유지관리 범위의 비공개 베타 개발 마무리로 판단한다. 모든 모델에서 이득을 주는 제품, 무결함, 상업 인증, 모든 OS 지원이나 GitHub 인기 목표 달성을 주장하지 않는다. 실제 사람의 편익은 미측정이며, 두 과제의 모델 비교에서는 추가 정확도 효과가 관측되지 않았다. 공개 차단 조건이 해결될 때까지 공개/마켓 등록은 보류한다.

## 보고서 우선 진입 0.3.23

README·배포 안내·START.html의 첫 경로를 원자료 연결→보고서 사본 검산→수정·재검산으로 통일했다. CSV 연결은 접지 않고, 실습과 스킬 설치는 선택 영역에 둔다. 스킬은 기본 미선택이며 분모·연구 비교·행정 상태라는 사용자의 명시 선택으로 한 개씩 확인할 수 있다.

자기 CSV에는 열 이름이 명확한 후보와 값 예시를 보여준다. 후보가 겹치면 선택하지 않는다. 판정 값의 뜻·집단·범위 확인은 필수이며 저장한 매핑의 의미는 재사용 중 자동 변경하지 않는다. 화면은 업로드·설치·보고서 검사를 대신 실행하지 않고 파일/명령만 준비한다. 브라우저가 알려주는 파일명은 경로 힌트이므로 명령 실행 폴더와 실제 경로를 확인해야 한다.

실제 Chrome 오프라인 화면에서 CSV 연결·매핑 저장/재사용·모호한 헤더·잘못된 파일·언어별 명령 갱신, 선택 설치·홈·따옴표·360px 화면을 검증한다. 데스크톱/모바일 실화면도 확인한다. 성과·시간 측정 없이 기능과 잘못된 자동 선택 방지를 점검한 범위이며, 전체 결과·생략·ZIP 해시는 릴리스 영수증에 기록한다. 실제 비공개 제보 경로와 소유자 공개 승인 조건은 유지한다.

## 문서·스킬 정리 0.3.24

연구·행정·데이터 작업 지침을 기본 제품으로 정리하고 보고서 검사기는 선택 도구로 배치했다. 사용자 안내에서 과거 점검/출시 본문을 기존 기록 링크로 대체했다. 한국어 업무 제목은 본문·Codex 표시·선택 화면에서 맞추고 영문 식별자·프로필·설치 경로는 보존했다. 선택 카탈로그의 titles/summaries는 표시용이며 실제 설치는 기존 skills ID로 수행한다.

OpenAI Plugins와 Anthropic Skills의 업무별 이름, 짧은 시작 절차, 상황별 참고 연결을 비교했다. 본문은 새로 작성했으며 코드·문구를 복사하거나 연결 서비스를 설치하지 않았다. 현재 main 문서를 읽은 비교 범위와 URL은 catalog/upstreams.json의 documentation_review에 기록했다. 과거 고정 commit과 라이선스 기록은 보존한다.

11개 본문의 입력·산식·연구 근거·재현·기관 자료·변경 권한을 유지하고 메타 설명과 중복 절차를 줄였다. 본문 길이 감소는 파일 크기 변화이며 실제 토큰·시간·성과 개선 측정으로 표시하지 않는다. 로컬 회귀·ZIP 설치·실제 오프라인 화면과 독립 리뷰의 결과는 릴리스 검증 기록에 남긴다. 공개 제보 경로와 소유자 공개 승인 조건은 그대로다.
