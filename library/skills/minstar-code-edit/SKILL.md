---
name: minstar-code-edit
description: Implement features, fixes or refactors with the smallest complete change and checks matched to its impact. Use code-review for audit-only requests.
license: MIT
metadata:
  maturity: experimental
---

# 코드 수정

현재 요구와 기존 구현을 확인하고 필요한 동작을 끝까지 반영한다.

- 기존 코드·표준 기능을 재사용하고 입력 검증·오류 처리·공개 계약을 보존한다. 요청에 필요하지 않은 계층·설정·의존성을 추가하지 않는다.
- 변경한 이름·산식·계약의 호출자와 제공 파일을 확인한다. 문서나 기대 결과만 고치는 대신 실제 구현과 영향을 함께 수정한다.
- 오류는 재현 조건과 원인을 확인하고, 변경에 맞는 검증을 실행한다. 변경 없는 입력·코드의 유효한 검증은 재사용한다.
- 필수 검사 실패가 있으면 원인을 해결하기 전 제출·배포를 진행하지 않는다. 여러 검증 명령을 묶을 때는 [실패 중단 예시](references/verification.md)를 따른다.
- 결과, 실행한 검사와 미실행·남은 필수 작업을 짧게 보고한다. 설치·비용·외부 변경은 현재 요청과 권한 안에서 수행한다.

간헐 오류·성능 문제나 요구 변경의 영향이 크면 [상세 수정 절차](references/edit-workflow.md)를 읽는다.
