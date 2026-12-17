# 내장 CSV 실습 / Built-in CSV practice

이 문서는 패키지 학습을 위한 선택 실습입니다. 실제 TASK·자료·산출물이 있으면 바깥 README의 실제 과제 경로를 사용하세요. / Optional package practice only: use the outer README for an actual supplied task.

# Minstar 공개 후보: 첫 보고서 / First report

이 ZIP은 비공개 공개 후보입니다. 첫 실습은 아래 경로 하나만 따라갑니다. `evidence/`와 선택 실습 `examples/first-report`는 첫 작업에 필요하지 않습니다.

## 1. 압축 해제와 실행 위치

이 ZIP을 파일 탐색기나 ZIP 도구로 풉니다. ZIP 자체를 텍스트 파일처럼 읽지 않습니다. `library/minstar-agent-skills.zip`도 새 폴더에 풉니다. **이후 모든 명령은 안쪽의 `scripts/`와 `examples/`가 보이는 폴더에서 실행합니다.** 바깥 스냅샷 폴더와 구분하세요.

실행 확인 환경은 Windows x64 Python 3.12.12입니다. 아래 `python`이 사용할 인터프리터를 가리키는지 확인하세요. 한글을 터미널로 읽을 때 Python은 `-X utf8`, PowerShell은 `Get-Content -Encoding utf8`을 사용합니다. 프로그램에서 출력을 캡처하면 UTF-8로 해석하세요.

## 2. 실습 사본과 실습용 홈

새 폴더에서 한 번만 실행합니다. FIRST_WORK/FIRST_HOME이 이미 있으면 덮어쓰지 말고 새 작업 폴더를 사용하세요. 영문은 `draft.ko.md`를 `draft.en.md`로 바꿉니다.

```text
python -X utf8 -c "from pathlib import Path; p=Path('FIRST_WORK'); p.mkdir(); Path('FIRST_HOME').mkdir(); (p/'report.md').write_bytes(Path('examples/mapped-inspections/draft.ko.md').read_bytes())"
python -X utf8 -B scripts/csv_setup.py inspect examples/mapped-inspections/raw.csv --mapping examples/mapped-inspections/mapping.json
```

FIRST_HOME은 이 실습에서 개인 홈의 스킬을 상속하지 않고 설치 위치를 확인하기 위한 빈 폴더입니다. 호스트의 파일 접근 권한은 별도로 설정합니다. 일반 프로젝트에 같은 빈 홈을 매번 만들 필요는 없습니다.

## 3. 분석 스킬 하나 설치·읽기

첫 명령의 파일 계획을 확인한 뒤 둘째 명령으로 설치합니다. Gemini 파일 배치는 `--runtime gemini`, Claude는 `--runtime claude`로 바꿉니다. 실제 Gemini/Claude CLI 실행은 미측정입니다.

```text
python -X utf8 -B scripts/manage.py install --skills minstar-data-analysis --runtime codex --project FIRST_WORK --home FIRST_HOME
python -X utf8 -B scripts/manage.py install --skills minstar-data-analysis --runtime codex --project FIRST_WORK --home FIRST_HOME --apply
```

AI는 설치 출력의 `read_after_install` 본문을 읽고 원자료·매핑·초안을 대조합니다. 필요한 지침은 이 분석 스킬 한 개입니다. 다른 실습을 먼저 열거나 전역 스킬을 추가 설치하지 않습니다.

## 4. 첫 진단·사본 수정·재검산

```text
python -X utf8 -B scripts/report_check.py table examples/mapped-inspections/raw.csv FIRST_WORK/report.md --mapping examples/mapped-inspections/mapping.json --lang ko
```

영문 보고서는 `--lang en`을 사용합니다. 첫 진단은 **종료 1**로 잘못된 분모를 알립니다. 원자료에서 집계 범위·동일 ID 중복·대기 판정을 확인한 뒤 사본 `FIRST_WORK/report.md`의 잘못된 첫 문구만 고칩니다. 공동 최고·0%·미산출 등 정상 문장은 보존합니다. **위와 같은 명령을 다시 실행해 종료 0**인지 확인합니다. 원자료·매핑·원본 초안의 해시와 정상 문장도 그대로인지 대조하세요. 종료 2는 입력/실행/해석 미지원 진단을 읽고 처리합니다.

완료 산출물은 수정 보고서 사본과 전후 진단·짧은 변경 근거입니다. 이후에만 안쪽 README의 자기 CSV 연결·다른 실습으로 이동합니다. 이 안내형 AI 시험은 실제 사람의 이해도나 암묵적 스킬 자동 선택을 입증하지 않습니다.

## 원본·권리·공개 조건

동봉 라이브러리는 SNAPSHOT.json의 library_sha256과 내부 RELEASE.json으로 판본을 확인하며 가림 과정에서는 바꾸지 않습니다. `evidence/`는 별도 가림 사본입니다. `<LOCAL_HOME>`은 원래 홈 루트의 역할 표시이며 실행할 경로로 쓰지 않습니다. 원본 hash는 당시 비공개 파일 참조, 현재 사본 hash는 SNAPSHOT.json의 public_sha256입니다. 수치·사례 ID·판정·고지는 보존합니다. 과거 모델 실험을 새로 실행한 결과로 설명하지 않습니다.

Git 이력·원본·기존 배포는 계속 비공개 보존합니다. LICENSE·NOTICE와 내부 라이선스를 유지합니다. **현재 별도 비공개 제보 경로가 없으므로, 실제 수신 경로 확보·소유자 승인 전 공개하지 않습니다.**

## English

Extract this ZIP, then extract `library/minstar-agent-skills.zip` into a NEW folder. Open a terminal in the INNER folder containing scripts/ and examples/. Follow only steps2–4 above; do not open evidence/ or optional first-report exercises first. For English, use draft.en.md in the copy command and --lang en in both report checks. All other commands are identical. The executed baseline is Windows x64 Python3.12.12. Use Python -X utf8 for text reads and UTF-8 when capturing outputs.

Create FIRST_WORK and empty FIRST_HOME once. The latter confines installer lookup for this isolated practice; it is not needed for every real project. Preview/apply installs only minstar-data-analysis. Read the output read_after_install body in the same AI conversation. Count the supplied source/rules independently, run the first check (exit1), change only the incorrect phrase in the copy, and rerun the identical check (exit0). Preserve source/mapping/draft hashes and correct sentences. Then submit the copy plus diagnostics and a short source-based explanation. File placement is not a native CLI effectiveness test.

The bundled library is identified by SNAPSHOT.json and its inner RELEASE.json; redaction does not modify it. Redacted evidence copies have distinct public hashes; old hashes refer to private originals. Preserve numeric results, case IDs, judgments and mandatory notices. Historical model trials were not rerun. No Git history is included. Actual private security intake and owner approval remain public-release prerequisites. This is still a private candidate.
