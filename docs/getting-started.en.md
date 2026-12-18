# First use

[README](../README.en.md) · [한국어](getting-started.md)

## Start with the repository and your goal

Open your project in the AI host and copy the [Codex, Gemini or Claude starter prompt](../README.en.md#starter-prompts-by-host). Keep the repository URL and replace the goal line. Use available project sources; essential missing materials may require a question. Direct reading can skip installation and practice; follow the steps below only when downloading or installing a reusable copy.

## Download and locate the library

Download [minstar-skills-public.zip](https://github.com/minstar21/minstar-skills/releases/latest/download/minstar-skills-public.zip) and extract once. No private-repository permission is required. You should see README.md, library/ and snapshot/. The original snapshot ZIP is historical, not the first-use download. Leave snapshot/ alone unless reviewing old evidence.

For your own task, select a [skill](../README.en.md#skills-by-task), let your AI read library/skills/NAME/SKILL.md, and provide the actual source files, goal and requested output. Direct reading needs no Python installation step. To keep a project copy, follow the steps below.

## Install a project copy

Windows x64 Python 3.12.12 is the verified execution baseline. Open a terminal **in library/**, where scripts/manage.py exists. Replace C:/work/my-research with your existing authorized project folder.

```text
python --version
python -X utf8 -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "C:/work/my-research"
```

Review destination and changes; apply should be false. If correct, apply:

```text
python -X utf8 -B scripts/manage.py install --skills minstar-research-review --runtime codex --scope project --project "C:/work/my-research" --apply
```

After success, check status:

```text
python -X utf8 -B scripts/manage.py status --runtime codex --scope project --project "C:/work/my-research"
```

Stop on any command failure. Managed files should show status ok. Codex and Gemini use .agents/skills; Claude uses .claude/skills. Replace --runtime codex with --runtime gemini or --runtime claude in all commands when needed. These are file-layout contracts; native Gemini/Claude effects are unmeasured.

For task-folder-only access, choose a task-home path within the project (no need to create it first for project installation) and pass --home "C:/work/my-research/TASK_HOME" to **preview, apply and status**. This changes the user-skill comparison home, not the project destination. Normal installation checks existing user skills. See [scope/update/removal options](../library/docs/choose-skills.md).

## First output and reuse

Give your AI the returned read_after_install path and a concrete task:

> In C:/work/my-research, read .agents/skills/minstar-research-review/SKILL.md. Use experiment.csv and notes.md to create review.md. Explain comparison conditions, numerical evidence and remaining checks briefly. Preserve sources; do not infer causal effects from observations alone or modify other projects.

Keep process notes in the delivery message when needed; retain missing business facts such as the reporting period in the document itself. A short Markdown report does not require a PDF conversion unless the output request calls for it.

For administrative reporting, select minstar-admin-report and provide your work table, required form and output name. Python installs instructions; your AI writes the document. Check the actual output for correct figures, traceable sources and next work; do not invent owners, dates or approvals. Reuse the installed copy for the second task without reinstalling. Installation is not a guarantee of automatic discovery. AI-host login, access controls and pricing are separate from the local tools.

## Optional checker practice

Only when learning the checker, run from library/. Use new folder names if FIRST_WORK or FIRST_HOME already exists. Run one command at a time and inspect each result:

```text
python -X utf8 -c "from pathlib import Path; p=Path('FIRST_WORK'); p.mkdir(); Path('FIRST_HOME').mkdir(); (p/'report.md').write_bytes(Path('examples/mapped-inspections/draft.en.md').read_bytes())"
python -X utf8 -B scripts/csv_setup.py inspect examples/mapped-inspections/raw.csv --mapping examples/mapped-inspections/mapping.json
python -X utf8 -B scripts/report_check.py table examples/mapped-inspections/raw.csv FIRST_WORK/report.md --mapping examples/mapped-inspections/mapping.json --lang en
```

The final command initially exits 1 for the deliberately incorrect draft. Read the raw rows and mapping, correct the denominator in the copy, preserve correct statements, and rerun the final command. Exit 0 means supported checks passed; exit 2 needs input/execution/unsupported-case review. Do not carry practice answers into your real data. [Supported inputs](../library/docs/input-compatibility.md).

## Troubleshooting

Missing scripts/manage.py means you are outside library/. Installation conflicts require preserving and comparing local edits, not deleting the lock. If the AI does not use an installed skill, explicitly ask it to read read_after_install. If downloading fails, use the public [Releases page](https://github.com/minstar21/minstar-skills/releases/latest); private-source access is not required. SHA256SUMS can be compared with Get-FileHash ./minstar-skills-public.zip -Algorithm SHA256.

[General questions and defects](https://github.com/minstar21/minstar-skills/issues) · [Private vulnerability reporting](https://github.com/minstar21/minstar-skills/security/advisories/new). Never attach secrets, personal data or internal institutional documents. [Support](../library/docs/support.md).

## Creative work

For documents, slides, images or video, describe the audience, medium, intended character and existing brand. Select minstar-visual-design or task design. The skill provides direction; generation/editing requires tools in your host. A plan or prompt is not a completed render.
