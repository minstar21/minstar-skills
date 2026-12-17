# Minstar Agent Skills

[한국어](README.md) · [User guide](docs/user-guide.en.md) · [Other tasks](docs/skill-map.md)

**Work instructions you give your AI alongside a task.** Choose from 11 skills and 7 optional bundles for research, data, administrative writing and code. Install only what your current project needs.

## Get the library

<!-- releases:start -->
[Download skills ZIP: skills-v0.3.35](https://github.com/minstar21/minstar-agent-skills/releases/download/skills-v0.3.35/minstar-agent-skills.zip) · [Version, checksums and verification](https://github.com/minstar21/minstar-agent-skills/releases/tag/skills-v0.3.35)

Private repository read access is required. Existing ZIPs are not updated automatically. [Support](docs/support.md) · [Past releases and evaluations](https://github.com/minstar21/minstar-agent-skills/blob/skills-v0.3.35/docs/evaluation-history.md)
<!-- releases:end -->

## Start with your own materials

If you already have a goal and source files, **work on that task directly rather than doing the practice first**. Give the AI the project folder, sources and requested output:

> Project: [path]. Use [source files] to create [output file] for [goal]. Choose only needed skills from the supplied Minstar library at [path], read their bodies and complete the work. Preserve sources and the existing draft. Leave only requested outputs, do not invent missing values, and briefly state remaining checks.

For the current conversation, reading a permitted supplied `SKILL.md` can be sufficient without copying it into the project. Direct reading applies to the current conversation and does not establish installation or discovery in a later session. Use the [installation reference](docs/choose-skills.md#english) when installation is requested or a persistent project copy is needed. No skill name or answer key needs to be supplied in advance. Check [role boundaries](docs/skill-map.md) and use only procedures missing from the current task.

Examples, `FIRST_WORK` and local checkers are optional practice or supported numerical tools. Do not create a separate demo report or conversion file merely to get to the actual task.

## Practice without your own materials: a monthly report from a work table

Use six synthetic work records to create `FIRST_WORK/report.md`. Separate completed, in-progress and pending work without inventing owners or dates. Sign in to your AI host first. The steps below use **Windows PowerShell and Codex**. The maintained local-tool baseline is Windows x64 with Python 3.12.12. [Supported environments](docs/support.md)

### 1. Download and extract

Click **Download skills ZIP** above. Right-click the downloaded file and choose **Extract All**. Private repository read access is currently required.


Open the extracted folder until you see `README.md`, `scripts` and `skills`. See the [folder and terminal walkthrough](docs/user-guide.en.md#folders-and-terminal) for Python preparation and file verification.

### 2. Prepare a work folder

In that folder, right-click an empty area → **New → Folder** and name it `FIRST_WORK`. Copy `work.csv` and `brief.md` from `examples/monthly-report` into it. Preserve the original example. The sample records are Korean; the brief explains the fields and requests a Korean report.

```text
extracted folder
├─ README.md
├─ scripts
├─ skills
├─ examples/monthly-report
└─ FIRST_WORK
   ├─ work.csv
   └─ brief.md
```

### 3. Install one skill

In File Explorer's address bar for the folder containing `README.md`, type `powershell` and press Enter. Paste and run:

```text
python -B scripts/manage.py install --skills minstar-admin-report --runtime codex --scope project --project FIRST_WORK
```

This previews files. Check that `destination` points to `FIRST_WORK`, `apply` is `false`, and `changes` lists the proposed files. If correct, run:

```text
python -B scripts/manage.py install --skills minstar-admin-report --runtime codex --scope project --project FIRST_WORK --apply
```

After the command succeeds, check status.

```text
python -B scripts/manage.py status --runtime codex --scope project --project FIRST_WORK
```

Stop if the first command fails. After success, the status command should show installed files with `status: ok`. A shortened output example follows; paths and file counts vary.

```json
[{"path": ".agents/skills/minstar-admin-report/SKILL.md", "status": "ok"}]
```

### 4. Ask the AI to write

Select **FIRST_WORK as your Codex project**. If the current conversation already has access, continue there. Paste:

> Read .agents/skills/minstar-admin-report/SKILL.md. Use work.csv to create report.md according to brief.md. Preserve sources and correct existing statements. Briefly give the basis for figures and next tasks. Do not invent unconfirmed owners, dates or approvals. Do not change other projects.

### 5. Check the result

Open `FIRST_WORK/report.md`. It should contain work status, items awaiting confirmation and next tasks. Compare the completed/in-progress/pending total with the CSV record count. Check that missing owners and dates were not invented. This writing exercise does not require the optional numerical checker.

For your own work, supply actual source files, the required template and the output filename. Reuse installed skills in the same project; do not reinstall them for each report.

## Other tasks and maintenance

Use [skill roles](docs/skill-map.md) to choose another task. Skip installation if existing guidance suffices. The [selection reference](docs/choose-skills.md#english) covers multiple skills, user-wide installation, host paths, update and removal. See [project rule updates](skills/minstar-skill-update/SKILL.md) for lasting corrections and withdrawals.

[User guide](docs/user-guide.en.md) · [Optional report checker](docs/report-check.md) · [Support](docs/support.md) · [Runtime limits](docs/runtime-compatibility.md) · [Evaluation records](https://github.com/minstar21/minstar-agent-skills/blob/skills-v0.3.35/docs/evaluation-history.md)

Private beta under MIT. Local tools need no additional packages or model keys; AI work follows your host account, permissions and pricing. File installation does not establish automatic model selection or general accuracy/time/token gains. Keep institutional documents, personal data and credentials out of shared examples. **A working private security-reporting channel and owner approval remain prerequisites before public release.**

[Completion and limits](docs/release-closeout.md#최종-판정) · [Security](SECURITY.md) · [Privacy](PRIVACY.md) · [Public readiness](docs/public-readiness.md) · [License](LICENSE) · [Upstream notices](NOTICE.md)

On new research and administrative tasks, fresh AIs chose supplied skill bodies and completed both requested documents using 0.3.33. A separate AI checked sources, calculations, states and artifacts. Neither task required installation or demo data. Human usability and native automatic selection remain unmeasured. [Own-materials check](https://github.com/minstar21/minstar-agent-skills/blob/skills-v0.3.35/evals/fresh-purpose0334/README.md) · [Practice walkthrough](https://github.com/minstar21/minstar-agent-skills/blob/skills-v0.3.35/evals/beginner0333/README.md)
