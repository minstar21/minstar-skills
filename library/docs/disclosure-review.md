> **과거 검토 기록 / Historical audit.** 이 문서의 비공개 상태·공개 전 조건은 당시 기록입니다. 현재 다운로드·지원·문의는 [공개 README](../../README.md)와 [SECURITY.md](../../SECURITY.md)를 따릅니다. / Follow the public README and security policy for current use.

# 과거 기록 공개 범위와 출시 판단

검토일: 2026-12-04. 기준 커밋: `1dfd7db5aaaf2dc8ab80e7719de000b6ebdd07b6`. **비공개 베타는 사용 가능하며, 현재 저장소의 이력을 그대로 공개하는 것은 보류한다.** 이번 작업은 공개할 내용·가릴 내용·연락 경로를 판정한 것이다. 과거 평가 원본·해시·Git 이력을 다시 쓰거나 삭제하지 않았다. [값을 제외한 파일별 분류](../catalog/disclosure-review.json)를 함께 본다.

## 확인 범위

shallow가 아닌 로컬 Git 저장소의 commit 177개·blob 1,566개·주석 tag 5개와 중첩 ZIP 내부 파일 10,613개를 읽었다. author·committer·tagger를 모두 포함한다. 알려진 패턴의 원문 위치와 문맥을 대조하고, 이름·주소·매치 문자열은 새 문서와 공유 요약에 수록하지 않았다. 과거 [인증정보·라이선스 검사](prepublish-review.md)의 Gitleaks 탐지 0건과 외부 MIT 전문 두 건 일치는 변경 없는 자료에 재사용한다.

도달 불가 로컬 객체도 포함했으나 서버에서 삭제된 객체, 가져오지 않은 원격 참조, 이미지 OCR, 모든 인코딩·자유 서술의 개인정보 전체를 검증한 것은 아니다. 아래 수치는 중복 문자열의 **출현 수**이며 사람 수·독립 실행 수·유출 사고 수가 아니다.

## 공개·가림·보류 구분

| 대상 | 확인 결과 | 공개본 처리 |
|---|---|---|
| 합성 CSV·보고서·계산 결과 | 예제·재현에 필요한 업무 데이터와 산식 | 합성 표시와 검증 한계를 보존하고 공개 가능 |
| SHA·무결성 기록 | 휴대전화 형태 후보 195건 모두 64자리 16진수 해시 내부에 포함 | 숫자를 지우면 검증이 깨지므로 원형 보존. 실제 전화번호로 분류하지 않음 |
| 탐지 규칙·접근 차단 fixture | 홈 경로 후보 2건은 정규식 정의와 읽기 금지 경로 시험 | 코드·테스트를 보존. 실제 홈 경로 유출과 구별 |
| 실행 경로 | 나머지 7,633건은 실행 요청·로그·채점·제출 기록의 절대 홈 경로 | 원본은 비공개 보존. 공개 사본에서는 로컬 루트를 `<PROJECT>`·`<SKILL_LIBRARY>`처럼 역할별 표기로 치환하고 재현 가능성 재확인 |
| 원시 실행 ZIP·제출 JSON | 상세 명령·도구 요청·로컬 위치가 함께 남음 | 별도 검토·가림을 마친 새 사본만 공개. 현재 원시 자료와 기존 해시는 비공개 유지 |
| 라이선스·저작권 고지 | 직접 포함한 MIT 전문과 출처 | 저작자·권리 고지는 유지. 개인정보 가림을 이유로 필수 고지를 제거하지 않음 |
| 인증정보·실제 기관 문서·개인 사례 | 일반 제보·예제에 포함 금지 | 발견 시 배포 중단·자격증명 폐기/교체·권리 확인. 이번 분류를 부재 인증으로 표현하지 않음 |

가림이 필요한 기록은 현재 main에도 남아 있다. HEAD만 고치거나 새 커밋에서 파일을 지워도 태그·옛 커밋에는 원문이 남는다. 따라서 이 표를 만들었다는 이유로 현재 저장소 전체를 공개하지 않는다. 공개 사본은 원본과 다른 파일명·해시를 부여하고 원본에서 무엇을 가렸는지 기록한다. 경로 치환으로 과거 해시·실행 시각·정확도 수치를 바꾸거나, 가린 사본을 당시 원본이라고 설명하지 않는다.

## Git 식별정보

이메일 문자열 기준 식별정보는 4종이다. 작성자와 커미터가 같은 주소여도 한 종으로 셌다. **이는 실제 사람 4명이나 외부 기여자 수를 뜻하지 않는다.** 자동화·플랫폼 계정과 같은 사람의 여러 설정이 포함될 수 있다.

| 구분 | 역할 출현 수 | 판정 |
|---|---|---|
| 프로젝트 소유자 이름과 일치하는 noreply 별칭 | author 71·committer 3 | 표시된 가명 귀속을 보존 가능. 문자열 일치이며 계정 소유권·서명 검증 결과로 확대하지 않음 |
| GitHub 플랫폼 서비스 귀속 | committer 68 | 플랫폼 귀속 유지. 개인 연락처로 잘못 분류하지 않음 |
| 별도 noreply 귀속 | author 3·committer 3 | 비공개 원본의 귀속 보존. 소유자와의 관계가 확인되기 전 실제 기여자라고 단정하거나 임의로 다른 이름으로 바꾸지 않음 |
| 공개 확인이 없는 연락처 주소 | author 103·committer 103·tagger 5 | 주소와 연결 표시 이름은 공개 사본에서 가림/소유자 확인. 비공개 이력은 유지 |

기존 감사의 ‘기타 주소’에는 플랫폼 서비스 귀속이 포함돼 있었다. 이번에는 개인 연락처와 분리했다. 커밋·태그를 수정하면 ID·참조·검증 기록도 달라진다. 이력 재작성이나 공개 저장소 생성은 별도 소유자 결정이며 이번 작업에서 수행하지 않았다. 저작권 귀속은 이메일을 가려도 유지해야 한다.

## 비공개 취약점 제보

소유자는 **현재 별도 이메일·비공개 문의 경로가 없다**고 확인했다. GitHub의 repository security advisories·private vulnerability reporting은 [공개 저장소용 기능](https://docs.github.com/en/code-security/concepts/vulnerability-reporting-and-management/repository-security-advisories)이다. 이전 API 404를 단순 장애나 ‘활성 여부 미확인’만으로 두지 않고 이 지원 범위를 반영했다. `SECURITY.md` 작성은 제보 창구 개설과 다르다.

- 현재: 전용 비공개 수신 경로를 운영하지 않는다. 접근 가능한 비공개 저장소의 이슈도 모든 권한 보유자에게 보일 수 있으므로 최소 연락 요청만 남긴다. 비밀값·전체 로그·악용 상세·실제 원자료는 첨부하지 않는다. 소유자가 개별 비공개 경로를 합의할 때까지 상세 전달을 보류한다.
- 공개 전 필수 조건: 실제로 수신 가능한 비공개 연락 경로를 정하고 소유자가 수신 가능성을 확인한다. 임의의 이메일을 만들어 적거나 개인 주소를 제보 창구로 재사용하지 않는다.
- 공개 전환 후: 소유자 승인으로 공개한 경우 GitHub PVR를 활성화하고 `security/advisories/new`의 실제 양식 표시·정책 연결을 확인한다. 활성화·양식을 확인하기 전에는 그 URL을 운영 중인 수신 경로로 안내하지 않는다. 실제 취약점이나 시험 메시지를 보내지 않는다.

GitHub가 설명하는 [제보 절차](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately)를 따르며 응답 기한·포상금·상업 지원을 약속하지 않는다. 메일 발송·외부인 초대·보안 설정 변경은 수행하지 않았다.

## 최종 출시 평가

| 출시 범위 | 판정 | 필요한 조건 |
|---|---|---|
| 현재 비공개 베타 | 사용 가능 | 문서화한 Windows/Python·지원 스키마·명시적 스킬 읽기 범위로 사용 |
| 선별한 라이브러리 ZIP | 공개 베타 후보 | 원시 평가 ZIP을 포함하지 않는 배포 목록·현재 ZIP 재검증, 실제 제보 경로와 소유자 공개 승인 |
| 기존 저장소 전체 이력 공개 | 보류 | 실행 경로·원시 로그·연락처 주소의 공개 범위 처리, 별도 noreply 귀속 확인. 새 커밋 삭제만으로 완료하지 않음 |
| 상업용·기관 공식 도입 | 검증 부족 | 실사용 편익·기관 데이터/승인·지원 운영을 별도로 확인 |

권장 경로는 기존 저장소와 원시 근거를 비공개로 보존하고, 선별한 제품 스냅샷을 공개 후보로 삼는 것이다. 실제 공개·신규 저장소·이력 정리는 승인 후 수행한다. 이 문서 작업의 완료는 제품 효용·공개 승인·무결함 인증을 뜻하지 않는다. 새로운 스킬·미세 벤치마크를 더 만들어 위 조건을 대체하지 않는다.

## English

Keep the repository private. The reviewed local snapshot has 177 commits, 1,566 blobs, five annotated tags and 10,613 nested archive members. Classifications are occurrence counts: preserve 195 hash substrings and two detector/rejection fixtures; redact 7,633 local-root occurrences in public copies. Preserve original evidence privately and issue distinct public-copy hashes. The four email-based identities comprise an owner noreply alias, GitHub service attribution, a separate noreply attribution not yet linked to the owner, and one contact address not cleared for disclosure. They do not prove four human contributors. No actual name, email or email hash is included in the shared summary.

GitHub private vulnerability reporting is for public repositories; the owner confirmed that no alternative private contact currently exists. SECURITY states this honestly and prohibits sensitive details in issues. An actually received private contact route is a public-release prerequisite; after an authorized public transition, enable and inspect the PVR form without sending a report. No mail, invitations, public transition, history rewrite, Actions or blocked CLI were executed.

Private beta is usable within documented support. A curated library ZIP is a public-beta candidate after contact/owner gates. Publishing the existing complete history is on hold. Human benefit, cross-model effectiveness, institutional acceptance and commercial operations remain unverified.
