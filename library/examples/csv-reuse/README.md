# 자기 CSV 연결과 두 번째 보고서

[English](#english)

원자료 규칙을 읽고 매핑을 직접 만드는 한영 합성 실습이다. `researcher/TASK.md`는 연구자용 영어 과제, `admin/TASK.md`는 행정용 한국어 과제다. 두 과제 모두 CSV 두 회차와 보고서 두 편을 포함한다. 실습은 새 작업 폴더에서 진행한다.

1. `python -B scripts/csv_setup.py inspect CSV경로`로 열 이름과 행 수를 확인한다. 실제 값은 승인된 원장에서 확인한다.
2. `create --help` 또는 START.html에서 열·판정·보고 집단·범위를 명시해 새 매핑을 만든다.
3. 첫 보고서 사본을 검산하고 필요한 부분만 수정해 재검산한다.
4. 두 번째 CSV와 보고서를 같은 검산 명령에 지정한다. 이 명령이 매핑까지 재검증하므로 별도 연결 검사를 생략한다. 새 보고서가 맞으면 원문을 보존한다.

[행정 예제 명령과 기대 출력](../../../README.md#첫-검산과-다음-회차)은 `library/`에서 실행한다. TASK.md는 과거 평가용으로 일반 검산에는 별도 제출 기록이 필요 없다. 실제 기관·연구 자료는 포함하지 않는다. 자유 서술은 해석 미지원으로 나올 수 있으며 계산 오류와 구별해 직접 검토한다.

## English

Two synthetic first-use exercises contain two batches each: `researcher/TASK.md` in English and `admin/TASK.md` in Korean. Read the source rules, inspect your columns and values, create an explicit mapping with `csv_setup.py create --help` or START.html, check and repair a copy of report 1, then validate source 2 against the same mapping. Preserve correct report text. Do not alter source files or original reports. Run the [QC commands](../../../README.en.md#first-correction-and-reuse) from `library/`. TASK.md describes an earlier evaluation. Ordinary use skips the submission record. Unsupported prose requires source-based review and must not be treated as a false calculation.
