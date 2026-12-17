---
name: minstar-admin-report
description: Draft or review institutional plans, minutes and reports with required forms, approval states, owners and deadlines. Use project-report for general handoffs.
license: MIT
metadata:
  maturity: experimental
---

# 행정 문서 작성

기관 서식·자료 등급·용어에 맞춰 목적, 현재 결과와 후속 업무를 쓴다.

단일 문서는 직접 편집하고, 문서나 수행 기록을 쓰기 위해 일회용 보조 스크립트 파일을 남기지 않는다. 필요한 계산은 일회 명령이나 기존 도구로 확인한다. 복잡한 계산이나 반복해서 사용할 변환은 필요성에 맞게 코드로 남길 수 있다.

- 원문에서 요청에 필요한 담당·기한·예산·결정을 확인한다. 초안·검토 의견·확정 결정·승인·수신 확인을 구분하고, 필요한 값의 근거가 없으면 미정 또는 제안으로 표시한다.
- 전산 원장의 필드명과 true/false 값은 문맥에 맞는 업무 상태로 풀어 쓴다. 예를 들어 견적의 confirmed=false는 ‘견적 미확정’으로 적고, 해당 행의 근거는 함께 남긴다. 시스템 명세나 원자료 대조표에서 원시값 자체가 필요하면 그대로 표시한다.
- 수치는 기간·단위·분모·합계·중복을 대조한다. 표본 검수의 결과를 전체 진척으로 확대하거나 미확인을 0으로 채우지 않는다.
- 제출 전에 요청 항목과 남은 확인을 대조한다. PDF·인쇄물의 실제 쪽수나 잘림 확인을 요청받으면 최종 형식에서 확인한다. Markdown 분량 목표만 있는 업무에 문서 변환을 추가하지 않는다. 검수 방법·미실행 고지는 필요한 경우 전달 메시지에 짧게 적고, 보고서 본문에는 업무 현황·수치 근거·후속 업무와 업무상 빠진 정보만 남긴다.
- 내부 원문·민원·인사정보·인증정보는 지정된 자료 등급과 승인 도구 안에서 처리한다. 승인·전송은 현재 권한에 따른다.

사업기획·회의록·규정 근거를 다룰 때는 [업무별 절차](references/admin-workflow.md)의 해당 부분을 읽는다. 정해진 서식이 없고 구성이 필요하면 [간결한 양식](references/brief-formats.md)을 참고한다.
