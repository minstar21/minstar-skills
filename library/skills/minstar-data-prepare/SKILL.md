---
name: minstar-data-prepare
description: Clean, convert or join tables while preserving identifiers and checking missing values, duplicates and join keys. Use data-analysis for aggregation and report arithmetic.
license: MIT
---

# 데이터 전처리

한 행의 의미와 키를 확인하고 원본을 보존한 채 요청한 표를 만든다. 큰 파일은 헤더와 필요한 열의 건수부터 확인한다.

- 인코딩을 맞추고 코드·식별자는 문자열로 읽는다. 빈 값·0·비공개를 구분한다. KOSIS 자료는 기간·항목·분류 코드·단위를 보존한다.
- 지역 자료는 행정동·법정동 코드 종류와 기준일을 맞춰 연결한다.
- 완전히 같은 행과 키는 같지만 값이 다른 행을 구분한다. 병합 전 키 유일성, 병합 후 행 수·미매칭·누락 키를 확인한다. 기준표 전체가 대상이면 0건 항목도 남긴다.
- 입력·제외·출력 건수를 대조하고 요청한 출력만 저장한다.

CSV 구조 점검이 필요하면 스킬 폴더에서 `python scripts/csv_profile.py FILE.csv --encoding utf-8-sig`를 실행한다. 실제 경로·인코딩을 지정하고 키 중복 점검에는 `--key COLUMN`을 붙인다. 이 도구는 정제·병합을 수행하지 않는다.
