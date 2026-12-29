# First use

[README](../README.en.md) · [한국어](getting-started.md)

## Your CSV

Already using 0.3.44-rc.1? Open the included `library/START.html` and skip the download. [Handoff mode](../library/docs/report-check.md#handoff) is specific to the candidate.

Download the [starter ZIP](https://github.com/minstar21/minstar-skills/releases/download/skills-v0.3.43-docs.1/minstar-skills-start.zip) or the [full ZIP](https://github.com/minstar21/minstar-skills/releases/download/skills-v0.3.43/minstar-skills-public.zip). Extract once. In File Explorer, open `library`, type `powershell` into the address bar and press Enter. You should see `scripts/report_check.py` under this folder. No login or package installation is needed.

1. Keep the CSV and draft intact. Save a UTF-8 report copy in your project. Use this route for failure rates by group with pass, fail and missing outcomes. For [paired research JSON](../library/docs/input-compatibility.md#english), use your study plan.
2. Open [START.html](../library/START.html) locally, select English, then **Check a report → Connect your CSV**. Select your file. Check the suggested ID, group and outcome columns against the rows. Include groups with zero observations.
3. Map each outcome, choose the scope column and enter allowed values. In the [QC example](../README.en.md#first-correction-and-reuse), include only `holdout` in `cohort`. Confirm the definitions and select **Preview connection**. Compare excluded rows and `valid_denominator` with distinct pass + fail IDs. Pending results are excluded.
4. Select **Save mapping.json**. Put the file in your project with a new name if necessary. Enter the actual CSV, mapping and report copy paths. A filename alone may point to the wrong folder. Copy the command and run it from `library/`. Example paths:

```text
python -X utf8 -B scripts/report_check.py table 'C:/work/my-review/source-1.csv' 'C:/work/my-review/report-1.md' --mapping 'C:/work/my-review/mapping.json' --lang en --format summary
```

5. Check the overall counts and one group in `facts` against the records. Inspect `calculation_errors` and `unsupported` together. Edit only confirmed errors in the copy and run the same command again. Review unsupported clauses against the rows manually. Mark claims with missing evidence as unresolved. `match` covers the supported checks only.
6. Use **Load saved mapping** with the next source and copy. Reconfirm scope, groups and outcome meanings even if headers match. Filters can exclude new values before outcome validation. If definitions changed, use **New connection** and save a distinct mapping. Otherwise keep the saved path and skip downloading it again.

[Command line](../library/docs/report-check.md#english) · [Two batches](../library/examples/csv-reuse/README.md#english)

## One conversation

Use the [starter prompt](../README.en.md#starter-prompts-by-host) with the permitted folder, inputs and desired output. Read only the relevant skill. Skip installation if existing guidance suffices.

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

## Troubleshooting

Missing scripts/manage.py means you are outside library/. Installation conflicts require preserving and comparing local edits, not deleting the lock. If the AI does not use an installed skill, explicitly ask it to read read_after_install. If downloading fails, use the public [Releases page](https://github.com/minstar21/minstar-skills/releases/tag/skills-v0.3.43-docs.1); private-source access is not required. Use the SHA-256 in the starter release notes or SHA256SUMS from the full release. For the local candidate use the adjacent SHA256SUMS.

[General questions and defects](https://github.com/minstar21/minstar-skills/issues) · [Private vulnerability reporting](https://github.com/minstar21/minstar-skills/security/advisories/new). Never attach secrets, personal data or internal institutional documents. [Support](../library/docs/support.md).

## Creative work

For documents, slides, images or video, describe the audience, medium, intended character and existing brand. Select minstar-visual-design or task design. The skill provides direction; generation/editing requires tools in your host. A plan or prompt is not a completed render.
