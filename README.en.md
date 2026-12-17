# Minstar Skills

[한국어](README.md) · [Download ZIP](https://github.com/minstar21/minstar-skills/releases/latest/download/minstar-skills-public.zip) · [Step-by-step guide](docs/getting-started.en.md) · [Issues](https://github.com/minstar21/minstar-skills/issues) · [Security](SECURITY.md)

Eleven focused instructions for research, administrative reports, data work and code review. Select only the missing procedure, read its SKILL.md, and complete your actual task while preserving source data and correct text. No example exercise is required for a supplied task.

## First task

Download [minstar-skills-public.zip](https://github.com/minstar21/minstar-skills/releases/latest/download/minstar-skills-public.zip) and extract it once. You should see README.md and library/. The separate minstar-public-snapshot-original.zip is a historical archive, not the first-use download. Code → Download ZIP also works; enter its library/ folder. Choose a skill from the [task list](README.md#업무별-스킬). Tell your AI:

> Read [Minstar folder]/library/skills/[selected skill]/SKILL.md. In [authorized project folder], use [sources] to produce [requested output]. Preserve source data and correct text. Do not invent missing values, owners or deadlines. Deliver the requested output and a short statement of what was checked. Leave other projects unchanged.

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

## Evidence and scope

The skill procedures and Python code retain the skills-v0.3.35 baseline from snapshot-v0.1.9; this documentation revision updates public navigation and installation instructions. The [optional CSV exercise](docs/getting-started.en.md#optional-checker-practice) demonstrates diagnosis, copy editing and rechecking. Run its commands from the already-extracted library/; no second extraction is needed. A fresh offline lifecycle identified 2 failed cases among 5 valid records, corrected a 7-record denominator to 5 (40%), and passed rechecking. See [review](snapshot/PUBLIC-REVIEW.md), [audit](snapshot/AUDIT.json), and [lifecycle receipt](verification/post-redaction-lifecycle.json).

These are bounded tool/AI checks, not evidence of improved human productivity. An earlier easy-task AI comparison found no additional accuracy gain. Universal token/time savings, automatic activation across hosts and arbitrary report formats are unverified.

snapshot/ and archived audit documents preserve pre-publication conditions. Their old approval/contact flags are historical, not current usage requirements. Current library entry pages link to this public distribution and its security policy. Original Git history is not imported and the original repository stays private. [Provenance](PUBLICATION.md)

Use [Issues](https://github.com/minstar21/minstar-skills/issues) for questions and ordinary defects. Report security vulnerabilities [privately](https://github.com/minstar21/minstar-skills/security/advisories/new); never post credentials or sensitive data in Issues. Actions is disabled. [MIT](LICENSE) · [Notices](NOTICE.md).
