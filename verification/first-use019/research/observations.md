# 첫 사용 관측 기록

- 읽은 문서: minstar/README.md, project/TASK.md, project/study-notes.md, project/measures.csv, 배포본 library/skills/minstar-research-review/SKILL.md 및 설치 후 project/.agents/skills/minstar-research-review/SKILL.md.
- 선택: README 업무별 표에서 연구 근거 검토를 선택했다. 인과 주장·완전 사례·결측 검토가 핵심이며 이 스킬에 검산도 포함되어 하나만 설치했다. 다음 분기 재사용 요청 때문에 직접 읽기만 하는 방식 대신 프로젝트 설치를 진행했다.
- 실행: PowerShell Get-Content로 위 파일을 읽었다. library 작업 디렉터리에서 <PYTHON> -X utf8 -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project <허용폴더>/project --home <허용폴더>/project/TASK_HOME 으로 미리보기, 동일 명령에 --apply로 적용, status --runtime codex --scope project --project <동일경로> --home <동일홈>으로 확인했다. 모든 8개 파일이 ok였다.
- 계산: 일회 Python stdin(csv.DictReader, statistics.mean)으로 집단별 관측 수·평균과 두 값이 있는 사례의 개인별 후−전 평균을 계산했다. 별도 스크립트는 저장하지 않았다. tool 전체 5, 전4/22.50, 후4/16.25, 완전3/−5.6667; comparison 전체4, 전4/22.50, 후3/21.3333, 완전3/−2.6667. 보고서 수치와 원자료를 대조했다.
- 작성: PowerShell Set-Content로 project/review.md 한 편과 이 관측 기록을 작성했다. 마지막 Get-Content로 결과를 다시 읽었다.
- 막힘·모순·우회: 없음. README가 제한된 프로젝트의 --home 사용을 명시하여 최초 미리보기부터 적용했다. 네트워크·글로벌 스킬·실제 모델 CLI를 사용하지 않았다.
- 생략: 이미 목적과 자료가 있어 예제 실습, getting-started 추가 읽기, 다른 스킬 설치, 조건별 연구 참고 문서는 생략했다. 상세 재현계획·제품 대안 비교 요청이 아니므로 참고 문서를 추가로 열지 않았다. 유의확률 계산·자료 보간·새 실험은 수행하지 않았다.
- 추가 파일: 재사용 지침으로 .agents/skills/minstar-research-review 아래 SKILL.md, LICENSE.txt, agents/openai.yaml 및 references 5개, 설치 관리 lock 파일이 생성되었다. TASK_HOME은 프로젝트 내부로 지정했다. 업무 결과물은 review.md만 추가했으며 원자료는 쓰지 않았다.
