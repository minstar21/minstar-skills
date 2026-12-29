# 월간 보고서 검산 도입안

한 가지 정기 보고서에서 분모와 대상 집단을 두 회차에 걸쳐 대조하는 팀을 위한 도입안입니다. 예산 담당자와 데이터 관리자가 아래 조건을 검토한 뒤 범위를 정합니다. 별도 계약이 필요한 서비스 제안이며 현재 결제나 원자료 접수 창구를 운영하지 않습니다.

## 대상 업무와 준비 자료

- 행정 실적·연구 QC 보고서 중 고유 ID, 집단, 최종 판정, 보류 상태가 있는 CSV 한 종류와 UTF-8 보고서 사본을 사용합니다. [합성 예제](first-use-examples.md)로 양식부터 대조합니다.
- 연구 방법을 비교하는 팀은 대신 [사례별 연구 JSON](../library/docs/input-compatibility.md), 연구계획과 표 사본을 준비합니다. 분자와 분모 정의는 연구 책임자가 승인합니다.
- 비정형 PDF·HWP만 있거나 관측 자료로 인과관계를 판정해야 하면 해당 범위를 먼저 제외합니다. 확인할 수 없는 주장이 핵심이면 도입을 보류합니다.

## 담당 업무와 인수 기준

| 단계 | 담당자와 작업 | 고객에게 남는 자료 |
|---|---|---|
| 적용 범위 | 업무 담당자가 대상, 제외 조건, 중복 처리와 분모를 확정하고 지원 담당자가 합성 자료로 검산 가능 구간을 확인 | 한 장의 기준표와 직접 확인할 항목 |
| 첫 회차 | 승인된 고객 환경에서 원장과 보고서 사본을 연결하고 전체·한 집단을 직접 대조한 뒤 확인된 오류만 수정 | 매핑 또는 연구계획, 수정 사본, 재검산 결과 |
| 다음 회차 | 다른 담당자가 다음 자료로 같은 절차를 독립 수행. 기준이 달라지면 새 매핑이나 계획으로 분리 | 재사용 여부, 변경 이유, 미확인 내용과 담당자 |

인수 시 원본 보존, 정상 문장 유지, 알려진 오류의 발견과 수정, 미지원 항목 구분을 확인합니다. 두 번째 자료가 없으면 재사용 평가는 대기 상태로 남깁니다. 내부 검토자가 원자료와 불일치를 확인하면 제출을 보류하고 기준부터 다시 확인합니다.

## 자료 보호와 연락 범위

실제 자료·경로·화면·로그는 고객 환경에 둡니다. 외부 지원에는 합성 예제와 승인된 [판정 네 항목](../library/docs/report-check.md#인계용-판정)만 사용합니다. 고객이 정한 보관 기간과 폐기 책임을 착수 전에 기록합니다. 자동 제출, 상시 모니터링, 법률·연구 타당성 인증은 범위에서 제외합니다.

일반 질문은 [Issues](https://github.com/minstar21/minstar-skills/issues), 보안 문제는 [비공개 제보](../SECURITY.md)로 받습니다. 두 곳 모두 계약 내용이나 실제 데이터를 올리지 마세요.

## English

A proposed engagement covers one recurring report and two cycles. Choose a supported CSV with a draft, or paired research JSON with its study plan and table. Agree on scope and exclusions with the data owner. Reproduce a known error on synthetic inputs, reconcile totals and one group locally, repair only confirmed errors in a copy, and repeat the check. A second operator should handle the next batch independently, revising the mapping if definitions changed. Leave reuse pending until a second batch exists.

The team retains the rules, corrected copy, verified scope and list of unresolved claims. Keep real records inside the approved customer environment. Use only synthetic examples and permitted [status fields](../library/docs/report-check.md#handoff) for external support. This proposal excludes hosting, automated submission, certification and guaranteed response times. No orders or private datasets are accepted through Issues.
