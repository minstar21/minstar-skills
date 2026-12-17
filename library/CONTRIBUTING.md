# 기여 방법

스킬 수보다 사용자가 올바른 결과를 얻는지 먼저 확인한다. 작은 수정은 해당 위치만 고치고, 기존 스킬의 참조 보강으로 해결되면 새 스킬을 만들지 않는다.

1. 설치·도구 오류는 [버그 양식](.github/ISSUE_TEMPLATE/bug_report.yml), 새 절차 제안은 [스킬 요청 양식](.github/ISSUE_TEMPLATE/skill_request.yml), 실제 사용 피드백은 [기존 양식](.github/ISSUE_TEMPLATE/skill-feedback.yml)을 고른다. 버그는 최소 합성 입력으로 재현한다. 원자료·인증정보·대화 전문은 첨부하지 않는다.
2. `skills/`의 업무 절차, `profiles/`의 선택 목록, `templates/`의 연결 지침 중 변경 위치를 고른다. 프로젝트 데이터·경로·진행 상태는 라이브러리에 넣지 않는다.
3. 외부 내용을 가져오면 원문 경로·commit·라이선스·직접 복사/수정/참고 여부를 `catalog/upstreams.json`과 필요한 `NOTICE.md`에 남긴다. 라이선스 고지는 보존한다.
4. 관련 로컬 검사를 실행한다. 설치·패키징 변경은 전체 unittest와 아래 validate, 브라우저 계산 변경은 Node 검사도 실행한다. 미실행·skip을 그대로 보고한다.

```text
python -m unittest discover -s tests -v
python scripts/manage.py validate
node --test examples/unit-audit/check.test.js
```

효과를 주장하는 지침 변경은 스킬 미적용 조건, 같은 설정의 새 과제, 실패·정상 보존 사례를 함께 비교한다. 개발에 쓴 예제를 독립 평가로 다시 세지 않는다. 정확도·시간·캐시 포함/제외 토큰·불필요한 작업을 구분한다. 자세한 기준은 [AI 지침 평가](skills/minstar-research-review/references/agent-evaluation.md)를 따른다. 모델 비교는 계정 사용량과 권한이 필요하므로 문서 수정마다 실행하지 않는다.

PR에는 사용자에게 바뀌는 동작, 변경 이유, 검증 명령·결과·미실행을 적는다. 일상 검사는 로컬에서 끝내고 확인용 Actions·태그를 만들지 않는다. 필수 검사·브랜치 보호는 지킨다. 개인정보·기관 원문·인증정보는 [보안 절차](SECURITY.md)를 따른다. 설치 경로 검사는 CLI의 실제 모델 성과와 구분한다.

현재 `minstar21` 한 명이 유지관리하는 비공개 베타다. 이슈·PR은 검토 제안이며 채택·답변 기한을 보장하지 않는다. 같은 원인의 이슈가 있으면 재현 조건을 보태고, 새 스킬은 기존 절차로 해결되지 않는 작업과 적용 제외 사례를 설명한다. 모델 API·유료 서비스·전체 이력 검사는 문서 수정의 기본 검증으로 요구하지 않는다. 공개 전 조건과 남은 검증은 [공개 준비 검토](docs/public-readiness.md), 런타임별 범위는 [지원 문서](docs/support.md)에 정리한다.
