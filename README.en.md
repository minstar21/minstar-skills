# Minstar Skills

[한국어](README.md) · [Download ZIP](https://github.com/minstar21/minstar-skills/releases/latest/download/minstar-skills-public.zip) · [Step-by-step guide](docs/getting-started.en.md) · [Issues](https://github.com/minstar21/minstar-skills/issues) · [Security](SECURITY.md)

Twelve focused instructions for research, administrative reports, data work and code review. Select only the missing procedure, read its SKILL.md, and complete your actual task while preserving source data and correct text. No example exercise is required for a supplied task.

## Useful work and completion scope

Use the library to review research comparisons, missing data and interpretation; prepare administrative reports with distinct work, budget and follow-up states; or check reported numbers in supported CSV/JSON schemas. Preparation, chart and code-review instructions are available when the task needs them.

**The first public scope is complete:** 12 skills, project installation, bilingual guides, schema-specific local checks and public distribution. Two same-host AI first-use tasks and an independent review covered skill selection through research/admin document creation.

**Remaining limits:** general accuracy, time and token gains are unmeasured. Gemini/Claude support is file-layout compatibility, with native CLI effects unmeasured. Automatic selection, unsupported data shapes, output effects of the latest wording changes and actual second-task reuse have separate unverified boundaries. See the [first-use evidence and limits](verification/first-use019/README.md).

**Maintenance:** address reproducible defects, omissions and guide problems reported during actual use, using minimal examples and scoped fixes. Do not expand features or skills without demonstrated use cases or schedule repeated benchmarks. Routine checks stay local; Actions remains disabled.

## Starter prompts by host

Open your new project folder in the AI host. Keep the repository URL and replace only the goal line below. The AI selects the necessary skills from the README and available project materials. If remote access is unavailable, extract the latest ZIP and provide its location. Missing essential sources may still require a question.

### Codex

```text
Skill repository: https://github.com/minstar21/minstar-skills
Goal: [describe the work and requested output in one line]

Work in the currently open project. Read existing project guidance and the repository README. Select and read only the skill bodies needed for the goal, then complete the actual task. Skip additions when existing guidance suffices.
Use direct reading for the current conversation. If installation is needed for repeated use, preview and apply only project-scoped installation with --runtime codex, targeting .agents/skills. Preserve local edits.
Preserve source data and other projects. Do not invent missing values; ask only for essential missing materials. Deliver only the requested outputs, without unrelated features, demos, scripts, reports or Actions. Put a brief change/verification note in the delivery message.
```

### Gemini

```text
Skill repository: https://github.com/minstar21/minstar-skills
Goal: [describe the work and requested output in one line]

Work in the currently open project. Read existing project guidance and the repository README. Select and read only the skill bodies needed for the goal, then complete the actual task. Skip additions when existing guidance suffices.
Use direct reading for the current conversation. If installation is needed for repeated use, preview and apply only project-scoped installation with --runtime gemini, targeting .agents/skills. Preserve local edits.
Preserve source data and other projects. Do not invent missing values; ask only for essential missing materials. Deliver only the requested outputs, without unrelated features, demos, scripts, reports or Actions. Put a brief change/verification note in the delivery message.
```

### Claude Code

```text
Skill repository: https://github.com/minstar21/minstar-skills
Goal: [describe the work and requested output in one line]

Work in the currently open project. Read existing project guidance and the repository README. Select and read only the skill bodies needed for the goal, then complete the actual task. Skip additions when existing guidance suffices.
Use direct reading for the current conversation. If installation is needed for repeated use, preview and apply only project-scoped installation with --runtime claude, targeting .claude/skills. Preserve local edits.
Preserve source data and other projects. Do not invent missing values; ask only for essential missing materials. Deliver only the requested outputs, without unrelated features, demos, scripts, reports or Actions. Put a brief change/verification note in the delivery message.
```

Run installer commands from library/. For folder-only access, set --home to a path within the authorized project from the first preview. File-layout support does not guarantee automatic selection. Native Gemini/Claude effects remain unmeasured; this prompt addition includes no new execution evidence.

## First task

Download [minstar-skills-public.zip](https://github.com/minstar21/minstar-skills/releases/latest/download/minstar-skills-public.zip) and extract it once. You should see README.md and library/. The separate minstar-public-snapshot-original.zip is a historical archive, not the first-use download. Code → Download ZIP also works; enter its library/ folder. Choose a skill from the [task list below](#skills-by-task). Tell your AI:

> Read [Minstar folder]/library/skills/[selected skill]/SKILL.md. In [authorized project folder], use [sources] to produce [requested output]. Preserve source data and correct text. Do not invent missing values, owners or deadlines. Create the requested output; put a brief verification note in the delivery message. Leave other projects unchanged.

If you do not know the skill name, tell your AI: “Read this library’s README, choose only the skill bodies needed for [goal] and [sources], and create [requested output]. Skip additions if existing instructions suffice. Preserve sources and other projects. Install reusable project guidance only when the requested scope calls for it.”

Direct reading works in the current conversation. For project installation, run from **library/** (Windows x64, Python 3.12.12 verified):

```text
python -X utf8 -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "PROJECT_PATH"
```

Replace PROJECT_PATH with an existing project path and review the preview. If correct, apply and then check status (stop if either command fails):

```text
python -X utf8 -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "PROJECT_PATH" --apply
python -X utf8 -B scripts/manage.py status --runtime codex --scope project --project "PROJECT_PATH"
```

Files should have status `ok`. Tell the AI to read the returned `read_after_install` path and continue your actual task. Python installs the instructions; your AI conversation performs the work. [Folders, examples and troubleshooting](docs/getting-started.en.md). Use `--runtime gemini` or `--runtime claude` for their file layouts. Codex/Gemini use `.agents/skills`; Claude uses `.claude/skills`. Native Gemini/Claude CLI effects remain unmeasured. For task-folder-only access, pass `--home "PROJECT_PATH/TASK_HOME"` from the first preview to avoid inspecting existing user-level skills. Host permissions are configured separately.

No additional Python dependencies or paid API are required by these tools; your AI host has its own usage terms. Installation does not guarantee autonomous skill selection. Skip installation when existing instructions suffice.

For document, slide, image and video art direction, use [minstar-visual-design](library/skills/minstar-visual-design/SKILL.md). It chooses visual direction and color roles; media production still needs the host’s actual tools. Aesthetic improvements and native activation are unmeasured.

[Document, poster and 16-second video examples with independent review](examples/visual-design/README.md) show composition, type hierarchy and information sequencing beyond palette changes. Initial defects and corrected artifacts are preserved. These are local authored demonstrations, not a causal model-effect study.

[Independent fresh-topic no-skill / skill comparison](examples/design-controlled/README.md) preserves unedited submissions. One pair used visual-design plus reporting guidance; it does not establish universal improvement or isolate the visual skill alone.

[Independent fresh-topic no-skill / skill comparison](examples/design-controlled/README.md) preserves unedited submissions. One pair used visual-design plus reporting guidance; it does not establish universal improvement or isolate the visual skill alone.

[Blinded fresh-topic comparison of 0.3.38](examples/design-blind038/README.md) preserves four unedited submissions and the locked anonymous verdict before condition disclosure. The treatment lost on the repair report because it linked two unsupported groups with equal counts; that defect remains in the original. A narrow group-linking instruction is added, not claimed as tested. Noun-phrase headings tied; quality gains were not universal.

[Blinded group-linking comparison of 0.3.39](examples/group-link039/README.md): both conditions corrected the false link and preserved valid facts and noun-phrase headings. The treatment repeated work descriptions, so control narrowly ranked higher. Original reports/verdict are preserved; only a narrow writing clarification is added.

## Skills by task

| Task | Skill ID |
|---|---|
| [Visual design and art direction](library/skills/minstar-visual-design/SKILL.md) | `minstar-visual-design` |
| [Clarify an ambiguous request](library/skills/minstar-clarify-intent/SKILL.md) | `minstar-clarify-intent` |
| [Keep work within scope](library/skills/minstar-task-focus/SKILL.md) | `minstar-task-focus` |
| [Explain results and hand over work](library/skills/minstar-project-report/SKILL.md) | `minstar-project-report` |
| [Review research evidence and interpretation](library/skills/minstar-research-review/SKILL.md) | `minstar-research-review` |
| [Prepare and clean data](library/skills/minstar-data-prepare/SKILL.md) | `minstar-data-prepare` |
| [Analyze data and check reported numbers](library/skills/minstar-data-analysis/SKILL.md) | `minstar-data-analysis` |
| [Create and review charts](library/skills/minstar-data-visualization/SKILL.md) | `minstar-data-visualization` |
| [Review code and cleanup candidates](library/skills/minstar-code-review/SKILL.md) | `minstar-code-review` |
| [Edit code](library/skills/minstar-code-edit/SKILL.md) | `minstar-code-edit` |
| [Write administrative reports](library/skills/minstar-admin-report/SKILL.md) | `minstar-admin-report` |
| [Maintain scoped conversation corrections](library/skills/minstar-skill-update/SKILL.md) | `minstar-skill-update` |

Start with the missing procedure only. Research review covers study design and interpretation; data analysis covers calculations and denominators; administrative writing covers institutional reports and follow-up work. Profiles are optional candidate groups, not prerequisites.

[First-use walkthrough](verification/first-use019/README.md): two fresh AI sessions selected one skill each and produced the requested research/admin document from new synthetic sources. Source files were preserved; no demo detour or extra business output was found. Administrative process commentary mixed into the report is recorded as a remaining issue. This was a same-host AI walkthrough, not a human or cross-host performance study.

## Evidence and scope

The Python code retains the skills-v0.3.35 baseline from snapshot-v0.1.9. Public navigation and installation instructions are updated, and the administrative writing instructions now distinguish business content, delivery notes and requested output formats. The [optional CSV exercise](docs/getting-started.en.md#optional-checker-practice) demonstrates diagnosis, copy editing and rechecking. Run its commands from the already-extracted library/; no second extraction is needed. A fresh offline lifecycle identified 2 failed cases among 5 valid records, corrected a 7-record denominator to 5 (40%), and passed rechecking. See [review](snapshot/PUBLIC-REVIEW.md), [audit](snapshot/AUDIT.json), and [lifecycle receipt](verification/post-redaction-lifecycle.json).

These are bounded tool/AI checks, not evidence of improved human productivity. An earlier easy-task AI comparison found no additional accuracy gain. Universal token/time savings, automatic activation across hosts and arbitrary report formats are unverified.

snapshot/ and archived audit documents preserve pre-publication conditions. Their old approval/contact flags are historical, not current usage requirements. Current library entry pages link to this public distribution and its security policy. Original Git history is not imported and the original repository stays private. [Provenance](PUBLICATION.md)

Use [Issues](https://github.com/minstar21/minstar-skills/issues) for questions and ordinary defects. Report security vulnerabilities [privately](https://github.com/minstar21/minstar-skills/security/advisories/new); never post credentials or sensitive data in Issues. Actions is disabled. [MIT](LICENSE) · [Notices](NOTICE.md).
