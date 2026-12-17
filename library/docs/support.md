# Support / 지원 범위

**Product / 제품:** 11 unique skills in 7 profiles. Report/input helpers are optional local tools; evaluation scripts and receipts document maintenance evidence.

**Version policy / 버전 기준:** Python 3.10은 코드 문법 하한입니다. 이번 판본의 유지관리 실행 기준은 **Windows x64 · CPython 3.12.12**입니다. 3.10/3.11·Linux·macOS 전체 실행은 미측정이며 아래 설치/파일 배치 지원과 구별합니다. 선택한 AI·그래프 도구의 의존성은 별도입니다. / Python 3.10 is the syntax floor; the maintained execution baseline for this release is Windows x64 CPython 3.12.12. Other Python/OS combinations require their own run before being advertised as tested.

**Minimum install / 최소 설치:** check the goal, output, allowed scope and existing project rules. If no procedure is missing, complete the task without extra skills. Otherwise select only exact skill names for missing procedures; profiles are candidate groups. `choose` is optional when names are unknown. Preview `install --skills NAME...`, apply with `--apply` only if needed, then after exit 0 read permitted `read_after_install` entries and complete the task in the same conversation. Reuse already installed, permitted skills. For folder-only access, create an empty `TASK_HOME` inside that folder and add `--home "TASK_HOME"` to install from its first preview; default conflict checking may hash existing user skills. `choose` does not accept `--home`. Retain the same home for status/update/removal. User-wide installation is an explicit choice. Do not combine a copied skill and the same host-managed plugin in one scope. A new conversation is optional. [Selection guide](choose-skills.md).

| Surface / 대상 | Contract / 지원 내용 | Evidence / 확인 범위 |
|---|---|---|
| Python CLI and installer | Python 3.10+ standard library; no pip or model key required for local checks | Windows Python 3.12.12 executed locally. Python 3.10 syntax checked; full 3.10/3.11 and other OS execution are not newly measured here |
| Installer path protection | Reject symlinks and junction mount-point tags at the managed root and below before writes, including systems without `Path.is_junction` | Actual Windows root/internal/outside junctions tested; synthetic metadata for other reparse tags. Ancestors above the selected root and cloud-file behavior are not comprehensively checked |
| Copied skill files | Preserve local edits; explicit preview/apply/update/remove; 11 skills, 7 profiles | Codex/Gemini/Claude directory and byte contracts tested as files |
| Codex plugin metadata | Experimental native catalog API on CLI 0.171.0-alpha.13.2 | Catalog + isolated data cache install/check/remove. Different CLI versions and automatic model choice require a separate check |
| Historical AI first-use trials | Guided walkthroughs plus blinded preparation/reuse with Codex-hosted researcher/admin subagents | Eight matched 0.3.0/no-added-body submissions and four new-record follow-ups. These historical trials shared host instructions; human benefit and native implicit selection remain unmeasured. [Receipts](https://github.com/minstar21/minstar-agent-skills/tree/skills-v0.3.1/evals/blind-reuse) |
| Gemini CLI account access | Individual free / Google AI Pro / Ultra service ended 2026-06-18; enterprise schedules and API access are separate | Official account documentation checked 2026-12-14. Existing `gemini` installer alias remains a file-layout route, not an access guarantee |
| Antigravity | Project `.agents/skills` and GEMINI/AGENTS context described by official migration documentation | Documentation alignment only; native installation, authentication and automatic activation unmeasured |
| Gemini / Claude / Antigravity actual CLI | Excluded from current model-effect evaluation | No blocked CLI authentication attempts, executions or retries |
| Report calculations | Bilingual research JSON/table and specified administrative CSV/Markdown/SVG schemas | Valid/invalid fixtures, evidence rows and fresh offline ZIP execution. Confirm source truth and schema mapping in your own project |

Host/account details and current official links: [runtime compatibility](runtime-compatibility.md). File-copy success, native activation and observed task quality are separate claims.

<!-- releases:start -->
**Release target / 추천 배포 대상:** [skills-v0.3.35](https://github.com/minstar21/minstar-agent-skills/releases/tag/skills-v0.3.35). The manifest describes this source's release target; confirm actual publication and asset availability on the release page. [plugins-v0.1.2](https://github.com/minstar21/minstar-agent-skills/releases/tag/plugins-v0.1.2) is a separate older plugin snapshot; [v0.2.0-pilot.10](https://github.com/minstar21/minstar-agent-skills/releases/tag/v0.2.0-pilot.10) is archived. Neither automatically receives current skill changes. Old archives remain immutable: inspect `source_commit` in `RELEASE.json` / `PACKAGE.json` and the matching checksum/verification receipt.

`minstar21` maintains the skill library, installer and supported calculation schemas. No hosted service, automatic update or response-time SLA is provided.
<!-- releases:end -->

Release documentation is generated only inside marked blocks from `catalog/releases.json`. After an authorized release-target change, run `python -B scripts/release_docs.py --write`, then `python -B scripts/release_docs.py --check`. The check is read-only and exits 1 on drift; it does not query GitHub publication state.

When Python/host APIs change, stop on incompatibility and retain the input/error/version. Validate the affected path locally before marking the new version supported. Reuse unchanged test receipts; do not run routine Actions or model benchmarks on every documentation edit. If an authentication or policy boundary blocks a CLI, leave that behavior unmeasured.

개인 수정 충돌은 보존·수동 병합한다. 이전 판본으로 돌아갈 때 그 프로필의 파일만 갱신되므로 새로 추가한 스킬·개인 지침도 따로 검토한다. 실제 기관 자료·인증정보를 예제·피드백에 넣지 않는다. Report failures with a small synthetic input, expected/actual result, release, Python and host versions. [Security / 보안](../SECURITY.md) · [Bilingual practice / 실습](../examples/first-report/README.en.md)

Optional input inspection: `python -B scripts/check_input.py SOURCE [--plan PLAN.json] --lang en` (default language ko). `ready` confirms supported input compatibility and always has `report_checked=false`; run the proposed checker separately. [Supported shapes and next steps](input-compatibility.md). Report checks cover only the documented schemas and rules.

Historical synthetic studies and their limits remain in [selective use](https://github.com/minstar21/minstar-agent-skills/tree/skills-v0.3.2/evals/selective-use), [repeated use](https://github.com/minstar21/minstar-agent-skills/tree/skills-v0.3.3/evals/repeated-use) and [scoped first use](https://github.com/minstar21/minstar-agent-skills/tree/main/evals/scoped-first-use). They do not establish human benefit, a stable speed gain, native automatic discovery or a host OS sandbox. Installer protections cover managed files; other AI access depends on host permissions. For page-limited outputs, inspect the actual PDF or print preview with an approved output tool.

The source remains private. A release target or this support document does not authorize publication; public release requires a separate owner decision and the [public-readiness checks](public-readiness.md).

[제품 구조·고정 출시 검사 / Product scope and fixed local checks](release-closeout.md)
