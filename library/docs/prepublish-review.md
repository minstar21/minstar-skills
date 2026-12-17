> **과거 검토 기록 / Historical audit.** 이 문서의 비공개 상태·공개 전 조건은 당시 기록입니다. 현재 다운로드·지원·문의는 [공개 README](../../README.md)와 [SECURITY.md](../../SECURITY.md)를 따릅니다. / Follow the public README and security policy for current use.

# 0.3.20 공개 전 점검

최신 판정: [과거 기록·Git 식별정보 상세 분류](disclosure-review.md)가 후보 처리와 제보 경로 상태를 갱신합니다. 홈 경로 후보 중 7,633건은 공개 사본 가림, 해시 후보 195건과 코드/fixture 2건은 보존입니다. 소유자는 별도 연락 경로가 없다고 확인했으며 GitHub PVR는 공개 저장소용입니다. 현재 이력 공개는 보류하고 비공개 베타를 유지합니다.

검토일: 2026-12-04. **비공개 베타 유지.** 새 기능·스킬·모델 시험은 추가하지 않았다. 대표 실습은 [CSV 보고서의 분모 수정](../examples/mapped-inspections/README.md)이다. 현재 판본의 실행 결과·최종 소스 커밋·ZIP 해시는 릴리스의 `release-verification.json`을 기준으로 읽는다.

## 0.3.20 당시 점검 범위와 판정

아래 표와 영문 요약은 상세 분류·소유자 답변 이전의 기록이다. 당시 개인정보 후보·제보 상태의 미확인을 현재 상태로 읽지 않는다. 현재 분류는 7,633건 가림·195건 해시 및 fixture2건 보존이며, 별도 연락 경로 없음이 확인됐다.

| 대상 | 확인과 처리 | 공개 전 남은 조건 |
|---|---|---|
| 첫 사용 | 기존 한영 CSV 한 사례를 원자료→선택 스킬 한 개→진단→수정 사본→재검산으로 연결. 본문 전후, 원본 보존과 정상 문장 보존을 로컬에서 확인 | 실제 사람의 이해도·업무시간은 미측정 |
| Python | 문법 하한 3.10과 실제 실행 기준 Windows x64 CPython 3.12.12를 구분 | 다른 OS/버전의 전체 실행을 확인한 뒤 테스트 지원 표 확대 |
| 인증정보 | shallow를 해제한 로컬 객체 저장소에서 기존 Gitleaks 8.30.1의 배포 checksum·실행 파일을 대조해 사용. 사전 점검 대상은 commit 175·blob 1,552·주석 tag 5개이며 중첩 ZIP 내부 파일 10,613개도 검사해 탐지 0건 | 원격에서 가져오지 못한 객체·이미지·임의 인코딩·규칙 밖 비밀정보는 범위 밖 |
| 개인정보 후보 | 별도 패턴 검사에서 홈 경로 7,635건·휴대전화 형태 195건. 대부분 과거 평가 ZIP의 실행 기록이며 후보는 개인정보 확정 건수가 아님. 값은 보고서에 수록하지 않음 | 과거 기록의 경로·식별정보 공개 범위는 소유자 확인 대기. 모든 후보를 무해하다고 판정하지 않음 |
| Git 식별정보 | 작성자/커미터 메타데이터를 유지하고 값은 새 보고서에서 가림 | 저장소 소유자가 공개할 이력과 식별정보 범위를 승인. 이력 재작성·과거 배포 삭제는 수행하지 않음 |
| 라이선스 | 11개 스킬 MIT 전문과 직접 포함한 외부 MIT 고지 2건을 확인. 아래 고정 원문을 다시 읽고 정규화한 전문 일치 확인 | 새 외부 자료를 추가하면 파일별로 별도 확인 |
| 배포 | 현재 ZIP의 manifest·원본 커밋·파일 hash·고지·안내 링크와 새 offline venv의 설치/첫 검산/제거를 확인 | 체크섬은 동일성 근거. 보안 서명·법률 인증으로 확대하지 않음 |
| 비공개 제보 | 기존 GitHub 인증으로 private-vulnerability-reporting 조회가 404여서 활성 여부 미확인. PRIVATE 저장소 유지 | 공개 전에 비공개 제보 기능 또는 실제 연락 경로를 설정·확인. 작동하는 보안 메일이 있다고 표시하지 않음 |
| main 보호 | GitHub 보호 설정 조회가 403. 설정 내용을 확인했다고 주장하지 않음 | 기존 PR 경로를 사용하고 서버가 강제하는 검사·리뷰·보호를 우회하지 않음 |

Gitleaks의 인증정보 검사와 개인정보 후보 판정은 다른 작업이다. 탐지 0건을 모든 개인정보의 부재로 표현하지 않는다. 이 점검은 로컬에 가져온 객체와 이번 배포 대상의 범위이며 모든 과거 릴리스 ZIP을 다시 다운로드한 결과는 아니다. 이전 2026-11-24 감사 ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records))의 범위·고지는 보존한다. 검사 과정에서 인증값·개인 주소·전체 실행 로그를 새 문서에 복사하지 않았다.

## 직접 포함한 외부 자료

- 시각화 스타일 일부 수정본: [SNL-UCSB 고정 MIT 전문](https://github.com/SNL-UCSB/data-visualization-skill/blob/a867e9582ef3b735b47fd66f0697cef141373907/LICENSE). `skills/minstar-data-visualization/scripts/LICENSE-upstream.txt`와 전문 대조.
- 소스 검증용 KOSIS fixture: [NomaDamas 고정 MIT 전문](https://github.com/NomaDamas/k-skill/blob/c41a11703b0ea25b8c5c3c62bd0f06f31997f7f8/LICENSE). `evals/tabular-work/LICENSE-kosis.txt`와 전문 대조. fixture 자체는 설치/라이브러리 ZIP에서 제외하고 고지는 유지.

Minstar 고유 작성물은 MIT다. 다른 참조는 [도입 기록](../catalog/upstreams.json)의 참고·변형·미도입 범위를 따른다. 이번 변경에서 새 외부 코드·자료·패키지를 추가하지 않았다. 외부 도구의 실행 파일과 인증정보는 ZIP에 넣지 않는다.

## 출시 판단

이번 완료 범위는 첫 사용 안내·실행 지원 표시·비공개 배포의 검증이다. 저장소 전체 공개는 [공개 조건](public-readiness.md)에 따라 이력/개인정보 공개 범위와 비공개 연락 경로를 먼저 확인한 뒤 소유자가 결정한다. 공개 준비 점검의 완료와 공개 승인·기관 승인·실사용 편익 입증을 구분한다. 공개를 위해 스킬이나 미세 벤치마크를 계속 늘리지 않는다.

## English — 0.3.20 pre-classification snapshot

The table and summary below preserve the earlier state. The disclosure review linked above supersedes the then-pending privacy and reporting conclusions: candidates are classified, no external contact exists, and GitHub PVR is for public repositories.

Private beta; no new feature, skill, microbenchmark, paid API, GPU or Actions. The representative bilingual walkthrough repairs one denominator while preserving sources and correct sentences. Python 3.10 is a syntax floor; Windows x64 CPython 3.12.12 is the executed baseline. Pinned MIT notices match both incorporated upstream sources; all eleven installed skills retain MIT notices.

The pre-change local object snapshot had 175 commits, 1,552 blobs and five annotated tags. Verified Gitleaks 8.30.1 included 10,613 nested archive members and reported zero secrets. A separate privacy inventory found 7,635 home-path and 195 phone-shaped candidates, largely historical evaluation archives. These are candidates, not confirmed personal records or cleared false positives. Historical execution metadata and Git identities still need the owner's disclosure decision before public visibility. No history rewrite or old-release deletion was performed.

GitHub private-reporting returned 404 and protection inspection 403; neither establishes an enabled reporting route or absent protection. Preserve server-enforced PR requirements. Confirm a real private reporting route before public release. The release receipt records the final source/archive/install/walkthrough checks; this document does not claim human benefit, native cross-model activation, complete OS coverage, or security/legal certification.
