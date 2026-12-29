# 처음부터 사용하기

[README](../README.md) · [English](getting-started.en.md)

## 내 CSV 연결

0.3.45를 이미 받았다면 동봉된 `library/START.html`을 여세요. [인계용 판정](../library/docs/report-check.md#인계용-판정)도 여기에서 선택할 수 있습니다.

[경량 시작본](https://github.com/minstar21/minstar-skills/releases/download/skills-v0.3.45/minstar-skills-start.zip) 또는 [전체본](https://github.com/minstar21/minstar-skills/releases/download/skills-v0.3.43/minstar-skills-public.zip)을 받아 **한 번만** 풉니다. 탐색기에서 `library`를 열고 주소 표시줄에 `powershell`을 입력한 뒤 Enter를 누릅니다. `scripts/report_check.py`가 이 폴더 아래에 있습니다. Windows x64 · Python 3.12.12 기준입니다.

```text
Minstar/library/START.html          열 연결과 명령 미리보기
Minstar/library/scripts/            Python 도구
C:/work/my-review/source-1.csv      내 원장
C:/work/my-review/report-1.md       초안에서 복사한 UTF-8 검토본
C:/work/my-review/mapping.json      이번에 새로 저장할 연결 규칙
```

1. 원장은 그대로 두고 보고서를 새 이름의 사본으로 준비하세요. 두 종류의 최종 판정과 대기·결측을 구분하는 집단별 비율에 적합합니다. [연구 JSON](../library/docs/input-compatibility.md)은 연구계획을 사용합니다.
2. 내려받은 [START.html](../library/START.html)을 브라우저에서 열고 **직접 검산 → 자기 CSV 연결 → 원자료**에서 CSV를 선택합니다. 추천 열을 원장과 대조해 고유 ID, 집단, 판정을 지정합니다. 누락된 보고 집단도 추가합니다.
3. 판정마다 정상·오류·미정을 연결합니다. 일부 사업만 보고하면 **추가 범위 열**과 포함 값을 적습니다. [행정 예제](../README.md#첫-검산과-다음-회차)에서는 `사업구분`에 `본사업`만 넣습니다. **열 의미 확인 → 연결 확인**을 누르고 제외 건수와 `valid_denominator`가 원장과 맞는지 봅니다. 분모는 중복을 뺀 정상+오류 건수입니다. 미정은 제외합니다.
4. **매핑 저장**을 눌러 `mapping.json`을 실제 작업 폴더에 둡니다. 기존 파일이 있으면 별도 이름을 씁니다. CSV·저장한 매핑·보고서 **사본**의 실제 경로를 넣습니다. 브라우저의 파일명만으로는 위치를 알 수 없습니다. 명령을 복사해 `library/`의 PowerShell에서 실행합니다. 경로 예시는 다음과 같습니다.

```text
python -X utf8 -B scripts/report_check.py table 'C:/work/my-review/source-1.csv' 'C:/work/my-review/report-1.md' --mapping 'C:/work/my-review/mapping.json' --lang ko --format summary
```

5. `facts`에서 전체와 한 집단의 분자·분모를 대조하세요. `calculation_errors`가 있으면 오류 위치를 원자료로 확인한 뒤 사본만 고치고 같은 명령을 다시 실행합니다. `unsupported`도 함께 확인하세요. 미지원 구절은 원장과 직접 비교하고 확인에 필요한 값이 없으면 그 부분만 보류합니다. `match`는 지원 범위의 일치입니다.
6. 다음 회차에는 새 원장과 새 사본을 지정합니다. **기존 매핑 재사용**으로 설정을 열고 열 의미·집단·유효 판정·제외 조건을 다시 봅니다. 열 이름이 같아도 대기가 최종 판정으로 바뀌거나 새 사업이 추가됐다면 **새 연결 설정**으로 새 매핑을 만드세요. 필터에서 빠진 행은 새 상태도 검사하지 않습니다. 같은 기준이면 기존 매핑 경로를 유지하고 새로 다운로드할 필요가 없습니다.

[명령만으로 연결하는 방법](../library/docs/report-check.md) · [한영 두 회차 예제](../library/examples/csv-reuse/README.md)

## 로컬 패치 · 선택 파일 확인

이 체크아웃의 START가 만든 명령은 선택한 CSV와 매핑의 SHA-256을 함께 전달합니다. 새 매핑은 다운로드한 파일을 그대로 사용하세요. 파일 경로를 바꾸더라도 실제 내용이 미리보기와 일치해야 합니다. 파일이 다르면 경로를 고치거나 변경된 파일을 화면에서 다시 열고 연결을 확인하세요. 보고서 사본은 오류를 수정한 뒤 같은 명령으로 재검산합니다.

| 화면에서 본 상태 | 할 일 |
|---|---|
| 모든 행이 제외됨 | 필터와 대상 집단을 확인합니다. 저장한 조건이 달라졌으면 새 연결로 새 매핑을 만듭니다. |
| 선택된 행의 유효 판정이 0건 | 정상 미산출입니다. 원장과 보고서 사본의 미산출 표기를 대조합니다. |
| 헤더만 있는 원장 | 정상적인 빈 회차인지 확인합니다. 저장한 규칙으로 검산할 수 있습니다. |

기존 CLI와 공개 0.3.45 ZIP은 기존 동작을 따릅니다. 새 화면이 만든 명령은 같은 체크아웃의 Python 검사기로 실행하세요.

## 설치 없이 읽기

[시작 프롬프트](../README.md#도구별-시작-프롬프트)에 업무를 적고 허용 폴더와 결과 파일을 지정하세요. 계산은 데이터 분석, 연구 해석은 연구 근거 검토, 기관 서식은 행정 보고 지침부터 확인합니다. 이미 충분한 지침이 있으면 추가 설치를 생략합니다.

## 프로젝트 설치

다음 대화에서도 쓰도록 파일을 프로젝트에 두고 싶을 때 설치합니다. Python 도구는 Windows x64·Python 3.12.12에서 실행 확인했습니다. 다른 운영체제·Python 판본은 [지원 범위](../library/docs/support.md)를 참고하세요. AI 서비스의 로그인·요금은 사용하는 호스트에서 확인합니다.

예를 들어 Minstar를 `C:/work/minstar-skills`에 풀고 실제 연구 프로젝트가 `C:/work/my-research`에 있다고 가정합니다. 두 경로는 자신의 폴더로 바꿉니다. 프로젝트 폴더가 없으면 먼저 만드세요. 탐색기에서 **Minstar의 library 폴더**를 열고 주소 표시줄에 `powershell`을 입력한 뒤 Enter를 누릅니다.

```text
python --version
python -X utf8 -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "C:/work/my-research"
```

미리보기는 파일을 설치하지 않습니다. `destination`이 내 프로젝트를 가리키고 `apply`가 `false`인지 확인합니다. 맞으면 적용합니다.

```text
python -X utf8 -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "C:/work/my-research" --apply
```

성공한 뒤 상태를 확인합니다. 명령이 실패하면 다음 단계로 넘어가지 마세요.

```text
python -X utf8 -B scripts/manage.py status --runtime codex --scope project --project "C:/work/my-research"
```

파일 상태가 다음처럼 `ok`이면 설치 파일과 기록이 일치합니다. 실제 출력에는 다른 파일도 함께 나옵니다.

```json
[{"path": ".agents/skills/minstar-research-review/SKILL.md", "status": "ok"}]
```

Codex·Gemini는 `.agents/skills`, Claude Code는 `.claude/skills`에 설치합니다. Gemini는 모든 명령의 `--runtime codex`를 `--runtime gemini`로, Claude는 `--runtime claude`로 바꿉니다. 이는 파일 배치 지원이며 Gemini·Claude 실제 CLI 동작 효과는 미측정입니다.

폴더 밖 접근이 제한된 과제는 프로젝트 안의 업무 전용 홈 경로를 정하고 **첫 미리보기·적용·상태 명령 모두에** `--home "C:/work/my-research/TASK_HOME"`을 붙입니다. 프로젝트 설치에서는 이 홈 폴더를 미리 만들 필요가 없습니다. 설치 위치는 프로젝트로 유지되고 기존 사용자 홈의 스킬 대조를 피합니다. 일반 설치는 기본 사용자 홈을 대조합니다. 전역 설치·갱신·제거는 [세부 옵션](../library/docs/choose-skills.md)에서 필요한 경우만 확인하세요.

## AI에게 첫 작업 요청

AI가 프로젝트 폴더를 읽을 수 있는지 확인하고 다음처럼 요청합니다. 파일명·목적은 실제 업무로 바꿉니다.

> C:/work/my-research에서 .agents/skills/minstar-research-review/SKILL.md를 읽고 experiment.csv와 notes.md로 연구 검토 메모 review.md를 작성하세요. 비교 조건·수치의 근거·다음 확인을 간결하게 적으세요. 관측값을 인과 효과로 단정하지 말고, 원자료와 다른 프로젝트는 보존하세요. 필요한 자료가 빠졌으면 무엇이 필요한지 적으세요.

검수 방법과 실행하지 않은 절차에 대한 설명은 필요한 경우 전달 메시지에 짧게 적습니다. 업무 본문에는 실제 현황·수치 근거·다음 업무를 남기고, 대상 월·기준일 등 업무상 빠진 정보는 유지합니다.

행정 업무라면 설치할 스킬을 `minstar-admin-report`로 바꾸고 실제 실적표·기관 서식·결과 파일을 지정합니다. 설치 출력의 `read_after_install`은 AI가 읽을 설명서 주소입니다. 자동 인식이 안 되면 그 주소를 직접 알려 주세요. 같은 대화에서 계속할 수 있습니다.

## 결과 확인과 다음 업무

요청한 파일을 열고 핵심 수치·근거·후속 업무가 자료와 맞는지 확인합니다. 없는 담당자·기한·승인이 추가되지 않았는지 봅니다. 다음 보고서는 설치를 반복하지 않고 새 자료와 결과 파일을 알려 줍니다. 매번 같은 예제나 검사기를 거칠 필요는 없습니다.

## 오류 해결과 문의

| 상황 | 확인 |
|---|---|
| scripts/manage.py가 없음 | 압축을 푼 폴더의 `library` 안에서 실행했는지 확인 |
| Python이 없거나 Store가 열림 | 개인 PC는 [Python 공식 설치 안내](https://www.python.org/downloads/windows/)와 PATH 설정 확인, 기관 PC는 승인된 설치 방법 사용 |
| 설치 충돌 | 기존 수정본을 보존하고 차이를 확인. lock 삭제나 강제 덮어쓰기로 우회하지 않음 |
| 설치했는데 AI가 쓰지 않음 | `read_after_install`의 본문을 읽고 현재 업무를 계속하도록 요청 |
| 다운로드 404 | [공개 Releases](https://github.com/minstar21/minstar-skills/releases/tag/skills-v0.3.45)에서 시작본 선택. 0.3.43 전체본은 위의 고정 링크 사용 |

시작본은 `Get-FileHash ./minstar-skills-start.zip -Algorithm SHA256` 결과를 0.3.45 릴리스의 SHA256SUMS와 비교합니다. 전체본은 `minstar-skills-public.zip`과 0.3.43의 SHA256SUMS를 사용합니다. 일반 문의는 [Issues](https://github.com/minstar21/minstar-skills/issues), 취약점은 [비공개 보안 제보](https://github.com/minstar21/minstar-skills/security/advisories/new)를 사용하세요. 개인정보·인증정보·기관 내부자료는 첨부하지 마세요.

## 디자인 업무

문서·슬라이드·이미지·영상 제작은 목적에 “독자·매체·원하는 분위기·기존 브랜드”를 알려 주세요. 스킬은 `minstar-visual-design`, 선택 도구의 task는 `design`입니다. 이름을 몰라도 README의 업무 목록에서 선택할 수 있습니다. 생성·편집 도구가 없는 경우 기획 지침과 실제 렌더 완료를 구분합니다.
