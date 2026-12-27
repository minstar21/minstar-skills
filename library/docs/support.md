# Support / 지원 범위

**Product / 제품:** 12 unique skills in 8 profiles. Report/input helpers are optional local tools; evaluation scripts and receipts document maintenance evidence.

**Version policy / 버전 기준:** Python 3.10은 코드 문법 하한입니다. 이번 판본의 유지관리 실행 기준은 **Windows x64 · CPython 3.12.12**입니다. 3.10/3.11·Linux·macOS 전체 실행은 미측정이며 아래 설치/파일 배치 지원과 구별합니다. 선택한 AI·그래프 도구의 의존성은 별도입니다. / Python 3.10 is the syntax floor; the maintained execution baseline for this release is Windows x64 CPython 3.12.12. Other Python/OS combinations require their own run before being advertised as tested.

**Minimum install / 최소 설치:** check the goal, output, allowed scope and existing project rules. If no procedure is missing, complete the task without extra skills. Otherwise select only exact skill names for missing procedures; profiles are candidate groups. `choose` is optional when names are unknown. Preview `install --skills NAME...`, apply with `--apply` only if needed, then after exit 0 read permitted `read_after_install` entries and complete the task in the same conversation. Reuse already installed, permitted skills. For folder-only access, choose a `TASK_HOME` path inside that folder (project installation does not need it created in advance) and add `--home "TASK_HOME"` to install from its first preview; default conflict checking may hash existing user skills. `choose` does not accept `--home`. Retain the same home for status/update/removal. User-wide installation is an explicit choice. Do not combine a copied skill and the same host-managed plugin in one scope. A new conversation is optional. [Selection guide](choose-skills.md).

| Surface / 대상 | Contract / 지원 내용 | Evidence / 확인 범위 |
|---|---|---|
| Python CLI and installer | Python 3.10+ standard library; no pip or model key required for local checks | Windows Python 3.12.12 executed locally. Python 3.10 syntax checked; full 3.10/3.11 and other OS execution are not newly measured here |
| Installer path protection | Reject symlinks and junction mount-point tags at the managed root and below before writes, including systems without `Path.is_junction` | Actual Windows root/internal/outside junctions tested; synthetic metadata for other reparse tags. Ancestors above the selected root and cloud-file behavior are not comprehensively checked |
| Copied skill files | Preserve local edits; explicit preview/apply/update/remove; 12 skills, 8 profiles | Codex/Gemini/Claude directory and byte contracts tested as files |
| Codex plugin metadata | Experimental native catalog API on CLI 0.171.0-alpha.13.2 | Catalog + isolated data cache install/check/remove. Different CLI versions and automatic model choice require a separate check |
| Historical AI first-use trials | Guided walkthroughs plus blinded preparation/reuse with Codex-hosted researcher/admin subagents | Eight matched 0.3.0/no-added-body submissions and four new-record follow-ups. These historical trials shared host instructions; human benefit and native implicit selection remain unmeasured. Receipts ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records)) |
| Gemini CLI account access | Individual free / Google AI Pro / Ultra service ended 2026-06-18; enterprise schedules and API access are separate | Official account documentation checked 2026-12-14. Existing `gemini` installer alias remains a file-layout route, not an access guarantee |
| Antigravity | Project `.agents/skills` and GEMINI/AGENTS context described by official migration documentation | Documentation alignment only; native installation, authentication and automatic activation unmeasured |
| Gemini / Claude / Antigravity actual CLI | Excluded from current model-effect evaluation | No blocked CLI authentication attempts, executions or retries |
| Report calculations | Bilingual research JSON/table and specified administrative CSV/Markdown/SVG schemas | Valid/invalid fixtures, evidence rows and fresh offline ZIP execution. Confirm source truth and schema mapping in your own project |

Host/account details and current official links: [runtime compatibility](runtime-compatibility.md). File-copy success, native activation and observed task quality are separate claims.

**Public download / 公開配布:** [minstar-skills-public.zip](https://github.com/minstar21/minstar-skills/releases/download/skills-v0.3.43/minstar-skills-public.zip). The baseline skills are skills-v0.3.35; current public documentation and its revision are identified in [PUBLICATION.md](../../PUBLICATION.md). Old assets are immutable and do not update automatically.

`minstar21` maintains the skills and local tools. No hosted service, automatic update or response-time SLA is provided.

This separate public distribution maintains its download links in the root README and uses a new public documentation revision. Historical private release generators are not the source of current public download URLs.

When Python/host APIs change, stop on incompatibility and retain the input/error/version. Validate the affected path locally before marking the new version supported. Reuse unchanged test receipts; do not run routine Actions or model benchmarks on every documentation edit. If an authentication or policy boundary blocks a CLI, leave that behavior unmeasured.

개인 수정 충돌은 보존·수동 병합한다. 이전 판본으로 돌아갈 때 그 프로필의 파일만 갱신되므로 새로 추가한 스킬·개인 지침도 따로 검토한다. 실제 기관 자료·인증정보를 예제·피드백에 넣지 않는다. Report failures with a small synthetic input, expected/actual result, release, Python and host versions. [Security / 보안](../SECURITY.md) · [Bilingual practice / 실습](../examples/first-report/README.en.md)

Optional input inspection: `python -B scripts/check_input.py SOURCE [--plan PLAN.json] --lang en` (default language ko). `ready` confirms supported input compatibility and always has `report_checked=false`; run the proposed checker separately. [Supported shapes and next steps](input-compatibility.md). Report checks cover only the documented schemas and rules.

Historical synthetic studies and their limits remain in selective use ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records)), repeated use ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records)) and scoped first use ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records)). They do not establish human benefit, a stable speed gain, native automatic discovery or a host OS sandbox. Installer protections cover managed files; other AI access depends on host permissions. When actual PDF/printed page-count verification is requested, inspect that final output; a short Markdown target alone does not require conversion.

The public snapshot is available without private-source permissions. The original source history stays private. Current security reports use [GitHub private reporting](https://github.com/minstar21/minstar-skills/security/advisories/new). Earlier readiness documents are historical audits, not outstanding user setup steps.

[제품 구조·고정 출시 검사 / Product scope and fixed local checks](https://github.com/minstar21/minstar-skills/blob/skills-v0.3.43/library/docs/release-closeout.md)
