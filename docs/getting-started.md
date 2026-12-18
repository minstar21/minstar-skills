# 처음부터 사용하기

[README](../README.md) · [English](getting-started.en.md)

## 레포 주소와 목적만으로 시작

새 프로젝트 폴더를 AI에서 열고 [Codex·Gemini·Claude 시작 프롬프트](../README.md#도구별-시작-프롬프트)를 복사하세요. 레포 주소는 유지하고 작업 목적만 바꾸면 됩니다. 현재 폴더의 자료를 먼저 사용하며 필수 자료가 빠졌을 때만 질문합니다. 필요한 본문을 읽는 것으로 충분하면 설치·실습을 생략하고, 반복 사용을 위해 설치할 때만 아래 절차를 따릅니다.

## 1. 다운로드와 폴더

[minstar-skills-public.zip 받기](https://github.com/minstar21/minstar-skills/releases/latest/download/minstar-skills-public.zip)를 누르고 **모두 압축 풀기**를 선택합니다. 로그인이나 비공개 저장소 권한은 필요 없습니다. 과거 원본 ZIP·검증 JSON·체크섬은 사용 시작에 필수 다운로드가 아닙니다.

```text
압축을 푼 폴더
├─ README.md             ← 전체 사용 안내
├─ SECURITY.md           ← 보안 제보
├─ docs/getting-started.md
├─ library
│  ├─ scripts/manage.py  ← 설치 도구
│  ├─ skills            ← 필요한 SKILL.md 선택
│  ├─ examples          ← 선택 실습용 합성 자료
│  └─ START.html        ← 선택·검산 도구 화면
└─ snapshot              ← 과거 기록, 첫 사용에는 열지 않아도 됨
```

내 자료가 있다면 그 프로젝트에서 바로 시작합니다. AI에게 원하는 결과 파일·자료·허용 폴더를 알려 주고 [업무 목록](../README.md#업무별-스킬)에서 필요한 본문만 읽도록 요청하세요. 직접 읽기에는 설치나 Python 실행이 필요 없습니다.

## 2. 프로젝트에 설치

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

## 3. AI에게 첫 작업 요청

AI가 프로젝트 폴더를 읽을 수 있는지 확인하고 다음처럼 요청합니다. 파일명·목적은 실제 업무로 바꿉니다.

> C:/work/my-research에서 .agents/skills/minstar-research-review/SKILL.md를 읽고 experiment.csv와 notes.md로 연구 검토 메모 review.md를 작성하세요. 비교 조건·수치의 근거·다음 확인을 간결하게 적으세요. 관측값을 인과 효과로 단정하지 말고, 원자료와 다른 프로젝트는 보존하세요. 필요한 자료가 빠졌으면 무엇이 필요한지 적으세요.

검수 방법과 실행하지 않은 절차에 대한 설명은 필요한 경우 전달 메시지에 짧게 적습니다. 업무 본문에는 실제 현황·수치 근거·다음 업무를 남기고, 대상 월·기준일 등 업무상 빠진 정보는 유지합니다.

행정 업무라면 설치할 스킬을 `minstar-admin-report`로 바꾸고 실제 실적표·기관 서식·결과 파일을 지정합니다. 설치 출력의 `read_after_install`은 AI가 읽을 설명서 주소입니다. 자동 인식이 안 되면 그 주소를 직접 알려 주세요. 같은 대화에서 계속할 수 있습니다.

## 4. 결과 확인과 다음 업무

요청한 파일을 열고 핵심 수치·근거·후속 업무가 자료와 맞는지 확인합니다. 없는 담당자·기한·승인이 추가되지 않았는지 봅니다. 다음 보고서는 설치를 반복하지 않고 새 자료와 결과 파일을 알려 줍니다. 매번 같은 예제나 검사기를 거칠 필요는 없습니다.

## 선택 검산 실습

보고 수치를 검사하는 도구를 연습할 때만 진행합니다. 이 안내도 **library 폴더에서 실행**합니다. FIRST_WORK·FIRST_HOME이 이미 있으면 새 이름으로 바꾸고 이후 명령에도 같은 이름을 사용하세요.

```text
python -X utf8 -c "from pathlib import Path; p=Path('FIRST_WORK'); p.mkdir(); Path('FIRST_HOME').mkdir(); (p/'report.md').write_bytes(Path('examples/mapped-inspections/draft.ko.md').read_bytes())"
python -X utf8 -B scripts/csv_setup.py inspect examples/mapped-inspections/raw.csv --mapping examples/mapped-inspections/mapping.json
python -X utf8 -B scripts/report_check.py table examples/mapped-inspections/raw.csv FIRST_WORK/report.md --mapping examples/mapped-inspections/mapping.json --lang ko
```

각 명령의 결과를 보고 다음 명령을 실행합니다. 마지막 진단의 종료 코드 `1`은 실습 초안의 오류를 뜻합니다. 원자료·매핑을 읽어 범위·중복·대기 판정을 확인하고 **사본**의 잘못된 분모를 수정한 뒤 마지막 명령을 다시 실행합니다. `0`은 지원하는 검사를 통과했다는 뜻이고, `2`는 입력·실행 오류 또는 미지원 내용을 확인해야 한다는 뜻입니다. 정상 문장은 보존합니다. 영어 실습은 `draft.en.md`, `--lang en`을 사용합니다. 실습 정답을 실제 업무 자료에 적용하지 마세요. [지원 입력](../library/docs/input-compatibility.md)

## 오류 해결과 문의

| 상황 | 확인 |
|---|---|
| scripts/manage.py가 없음 | 압축을 푼 폴더의 `library` 안에서 실행했는지 확인 |
| Python이 없거나 Store가 열림 | 개인 PC는 [Python 공식 설치 안내](https://www.python.org/downloads/windows/)와 PATH 설정 확인, 기관 PC는 승인된 설치 방법 사용 |
| 설치 충돌 | 기존 수정본을 보존하고 차이를 확인. lock 삭제나 강제 덮어쓰기로 우회하지 않음 |
| 설치했는데 AI가 쓰지 않음 | `read_after_install`의 본문을 읽고 현재 업무를 계속하도록 요청 |
| 다운로드 404 | [공개 Releases](https://github.com/minstar21/minstar-skills/releases/latest)에서 `minstar-skills-public.zip` 선택. 비공개 원본 접근 권한을 요청할 필요 없음 |

파일 검증은 Releases의 SHA256SUMS와 `Get-FileHash ./minstar-skills-public.zip -Algorithm SHA256` 결과를 비교합니다. 일반 문의는 [Issues](https://github.com/minstar21/minstar-skills/issues), 취약점은 [비공개 보안 제보](https://github.com/minstar21/minstar-skills/security/advisories/new)를 사용하세요. 개인정보·인증정보·기관 내부자료는 첨부하지 마세요.

## 디자인 업무

문서·슬라이드·이미지·영상 제작은 목적에 “독자·매체·원하는 분위기·기존 브랜드”를 알려 주세요. 스킬은 `minstar-visual-design`, 선택 도구의 task는 `design`입니다. 이름을 몰라도 README의 업무 목록에서 선택할 수 있습니다. 생성·편집 도구가 없는 경우 기획 지침과 실제 렌더 완료를 구분합니다.
