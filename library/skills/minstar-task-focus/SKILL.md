---
name: minstar-task-focus
description: Recover an agreed goal when examples, dependency repairs or follow-up ideas displace the requested work. Use clarify-intent for unresolved goals; skip routine tool calls.
license: MIT
metadata:
  maturity: experimental
---

# 작업 범위 점검

현재 목표·이번 산출물·완료 근거를 맞추고, 다음 행동이 어느 요구를 충족하는지 확인한다. 기존 명세나 계획이 충분하면 재사용한다.

- 완료에 필요한 작업은 허용된 범위에서 계속한다. 필요하지 않은 후속 기능·추가 모델·조사는 후보로 남긴다.
- 외부 저장소 이동, 실패 우회, 다른 데이터·모델 추가, 위임처럼 범위가 달라질 수 있는 시점에 목표와 의존성을 다시 확인한다.
- 목적·대상·권한을 바꾸는 선택이 필요하면 구체적인 대안과 영향을 확인한다. 사용자가 범위를 바꾸면 목표·완료 기준을 갱신하고 이미 허용된 일을 반복 승인받지 않는다.
- 위임할 때는 전체 목표·담당 범위·제출물·완료 조건·변경 금지 대상을 전달한다. 반환 결과를 현재 목표와 대조하고 부모 작업의 남은 필수 작업을 확인한다.
- 재개 시 기존 기록에서 완료 근거와 남은 항목을 복원한다. 도구 차단·자료 부족은 수행 누락과 구분하고 합성 실행을 실제 자료의 결과로 대신하지 않는다.
- 완료는 요청한 산출물과 실제 검증으로 판단한다. 수행 가능한 필수 수정·검증이 남으면 계속하고, 남은 제약과 다음 확인을 짧게 보고한다.

작업 전 중요한 모호함을 해소해야 하면 `minstar-clarify-intent`를 사용한다.
