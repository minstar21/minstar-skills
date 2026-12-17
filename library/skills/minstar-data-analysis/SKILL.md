---
name: minstar-data-analysis
description: Analyze tables or verify report counts, rates, rankings and distributions against source records. Use data-prepare for cleaning or joins and research-review for study validity.
license: MIT
---

# 데이터 분석·검산

질문에 맞는 집단·기간·단위와 한 행의 의미를 확인하고 필요한 열을 계산한다.

- 제공 표의 모집단 범위와 0건 그룹 포함 여부를 확인한다. 범위가 불확실하면 관측 집단과 빠진 정보를 밝힌다.
- 비율은 그룹별 분자·유효 분모를 함께 센다. 전체는 합산한 분자와 분모로 다시 계산하고, 분모가 0이면 미산출로 둔다.
- 기준 미만·이하 여부는 반올림 전 분자·분모로 비교한다. 실제 0과 미산출을 구분하며 반올림은 표시할 때 적용한다.
- 같은 기간·단위·집단을 비교한다. 비율 차이는 퍼센트포인트(%p), 상대 변화는 기준값 대비 백분율로 표시한다.
- 총계와 대표 그룹을 원자료로 대조하고, 보고문의 분자·분모·집계 범위·순위·미산출 이유가 계산과 맞는지 확인한다. 추론이 필요하면 가정과 불확실성을 설명한다.

검수 표본·전체 또는 수정 전후의 분모를 구분하기 어려우면 [분모 검토 예시](references/review-denominators.md)를 읽는다. 검산 도구와 안내가 작업 자료로 제공됐으면 [원자료 연결 명령](references/report-check.md)을 참고해 재사용한다.
