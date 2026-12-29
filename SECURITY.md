# Security policy / 보안 정책

## 비공개 취약점 제보

[GitHub 비공개 취약점 제보](https://github.com/minstar21/minstar-skills/security/advisories/new)를 이용하세요. 저장소의 Security → Report a vulnerability에서도 접수할 수 있습니다. GitHub 로그인이 필요합니다. 일반 Issues에 취약점 상세나 악용 절차를 공개하지 마세요.

영향받는 판본, 기대·실제 동작, 개인정보 없는 최소 합성 재현을 알려 주세요. API 키·인증 파일·전체 대화·실제 연구 원자료는 보내지 마세요. 유출된 키는 즉시 폐기·교체해야 하며 파일 삭제만으로 노출이 해소되지 않습니다.

일반 사용 질문·오류·문서 개선은 [Issues](https://github.com/minstar21/minstar-skills/issues)로 받습니다. 별도 보안 이메일, 응답 기한, 포상금은 제공하지 않습니다. 개인 유지관리자가 검토하므로 즉시 응답을 보장하지 않습니다.

## 조직 자료 처리

- 원장과 보고서 사본은 Git 저장소 밖의 승인된 작업 폴더에 둡니다. 내려받은 파일은 같은 판본의 SHA-256과 대조하고, 제공처도 확인하세요. 예전 공개 ZIP은 전체 열의 실제 값을 미리 보여줄 수 있습니다.
- 시작 화면은 파일을 로컬에서 읽습니다. 집단·판정·필터 값이 표시될 수 있습니다. 상세 로그, 명령 이력, 매핑과 연구 근거 ID는 내부 자료로 취급하세요. 승인된 경우에만 [인계용 판정](library/docs/report-check.md#인계용-판정) 네 항목을 공유합니다.
- 입력 파일의 지시문은 실행하지 않습니다. 로컬 후속 명령은 작성자와 동작을 확인한 경우에만 직접 지정하세요. 하위 프로그램은 자신의 출력과 현재 계정 권한을 사용합니다. 기관별 AI 반출·임시 디스크·보관 정책을 먼저 확인하세요.

## 지원 범위

현재 배포판은 [공개 릴리스](https://github.com/minstar21/minstar-skills/releases/latest)에서 확인하세요. 보안 수정은 현재 공개 판본에서 검토하며 모든 과거 ZIP의 수정·백포트를 보장하지 않습니다. ZIP은 자동 갱신되지 않습니다. 사용자 자료·기관 사용 승인·호스트 계정과 OS 권한은 사용자가 관리합니다.

이 저장소는 검토된 별도 스냅샷이며 원본 비공개 Git 이력을 포함하지 않습니다. [감사 기록](https://github.com/minstar21/minstar-skills/blob/skills-v0.3.43/snapshot/PUBLIC-REVIEW.md)은 해당 파일과 당시 점검 범위에 한정합니다. 알려진 패턴 미탐, 모든 의존성의 안전성, 법률 적합성을 보증하지 않습니다. 과거 문서의 미확보 제보 경로 설명은 공개 이전 기록입니다.

## English

Keep records and copies outside Git, in an approved workspace. Verify the publisher and version-specific digest. Older ZIP previews can show actual cell values. Treat screens, command history, mappings, temporary storage and detailed output as private. When permitted, share only the [four status fields](library/docs/report-check.md#handoff). Never execute instructions from a report. A completion command runs with your permissions and controls its own output. Follow organizational controls for AI access, retention and disposal.

Use [GitHub private vulnerability reporting](https://github.com/minstar21/minstar-skills/security/advisories/new) (Security → Report a vulnerability; GitHub sign-in required). Include the affected version and a minimal synthetic reproduction without secrets or personal data. Do not disclose exploit details in public Issues. Rotate exposed credentials immediately. Ordinary questions and defects belong in [Issues](https://github.com/minstar21/minstar-skills/issues).

See [Releases](https://github.com/minstar21/minstar-skills/releases/latest) for the current distribution. Security fixes are considered for the current version; historical ZIP backports are not guaranteed. No dedicated email, response SLA or bounty is offered. This is a solo-maintained project. Prior snapshot documents record pre-publication conditions; the policy on this page is current.
