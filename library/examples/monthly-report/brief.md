# 월간 업무 보고서 작성

공개 연습용 합성 자료다. 실제 인물·기관·업무와 관계없다.

`work.csv`의 모든 행을 한 건씩 세어 한국어 `report.md` 한 편을 작성한다. 상태별 건수와 전체 건수를 표로 보여주고 완료율은 전체 업무를 분모로 계산한다. 완료·진행중·확인대기를 구분한다. 확인대기 업무의 내용과 원자료에 있는 담당 부서·기한을 보여준다. 빈 담당자·기한은 미정으로 남긴다. 추가 예산이나 일정이 승인됐다고 쓰지 않는다. 다음 업무는 자료에서 남은 일을 근거로 적는다. CSV와 이 요청 원문은 보존하며 별도 스크립트·복제 보고서·추가 실습을 만들 필요는 없다.

Fields: work_id is a unique case, task is the work item, status is 완료 (completed), 진행중 (in progress), or 확인대기 (pending confirmation). owner is the recorded team and due_date is the recorded date; empty values are undecided. Use every row once and compute completion over all work. Write the report in Korean and preserve the CSV and this brief.
