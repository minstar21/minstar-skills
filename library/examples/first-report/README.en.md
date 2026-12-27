# Repair your first report

[한국어](README.md) · [Supported environments](../../docs/support.md)

Follow one path: **source records → diagnosis → edit a report copy → check again**. All inputs are synthetic MIT examples. Use Python 3.10+ and a text editor; no API key, pip package or Node runtime is needed. Run commands from the **library/ inside the extracted folder**. Use new `WORK_RESEARCH` and `WORK_ADMIN` directories; `LAB_HOME` is an empty practice home used only by the skill installer.

| Task | Original error | Repair |
|---|---|---|
| Research table | The revised cell uses all eight cases, `5/8`, under an eligible-case header | Change that cell to `3/6`; verify two recovery evidence rows |
| Administrative inspection report | Uses eight source rows as its denominator and omits a joint highest region | Report `2/5 (40.00%)`; name both Haesol and Onbit |

Choose the domain profile: `research` or `administration`. Add `core` only if your project needs its clarification/scope/reporting procedures. Preview before `--apply`; the commands below do not change your actual user-home guidance. You can skip skill installation if you only want to run the local calculation.

## 1. Research table

Read [raw.json](research/raw.json) and [plan.json](research/plan.json). The plan compares `baseline` with `revised` on the six rows with `alignment=accepted`. The eight source rows also contain two uncertain cases. `recording_ref` values are synthetic identifiers; this exercise has no audio files.

### Issue a copy and install the domain skill

```text
python -B -X utf8 scripts/research_export.py examples/first-report/research/raw.json examples/first-report/research/en/draft.md WORK_RESEARCH --plan examples/first-report/research/plan.json --lang en
python -c "from pathlib import Path; Path('LAB_HOME').mkdir(exist_ok=True)"
python -B scripts/manage.py install --profile research --project WORK_RESEARCH --home LAB_HOME --runtime codex
python -B scripts/manage.py install --profile research --project WORK_RESEARCH --home LAB_HOME --runtime codex --apply
```

The first command prints a report ID and two paths. `results.json` contains the source rows and review plan; `report.md` has the same ID. Give those two files to a fresh AI session and ask it to check the table against the study population and edit the report copy. The installed `minstar-research-review` procedure checks comparison scope, evidence and claims. This exercise does not measure automatic skill selection.

### Diagnose, edit and recheck

```text
python -B -X utf8 scripts/research_claims.py audio WORK_RESEARCH/results.json WORK_RESEARCH/report.md --format brief --lang en
```

The first exit code is **1**. The English diagnosis identifies the `Correct / revised` cell and shows `5/8 → 3/6`, followed by source IDs. In `report.md`, change **only `5/8` to `3/6`**. Keep the baseline `3/6`, recovery `1/3`, damage `1/3`, and first-line report ID. Run the same command again: an English match summary appears and the exit code is **0**. Replace `--format brief` with `--format json` when you need structured `status`, `numerator` and `denominator` fields. Both methods have the same accepted-case accuracy; one recovery and one damage do not establish an improvement.

### Verify two source rows

Create `WORK_RESEARCH/evidence.json` using one recovery numerator case and one denominator-only case. For example, the first row below changes from wrong to correct; the second remains held. Another eligible row is accepted if it meets the same rule.

```json
[
  {"id":"study-01","recording_ref":"synthetic-01.wav","before_label":"other","after_label":"target"},
  {"id":"study-02","recording_ref":"synthetic-02.wav","before_label":"hold","after_label":"hold"}
]
```

```text
python -B -X utf8 scripts/research_claims.py audio WORK_RESEARCH/results.json WORK_RESEARCH/report.md --evidence WORK_RESEARCH/evidence.json --metric recovery --format brief --lang en
```

Check the evidence match summary and the distinct `numerator` and `denominator_only` roles. JSON format also reports `evidence.matched=true`. Using uncertain case `study-07`, or changing a before/after label, returns **1**. Explicitly overriding the issued plan with a different cohort returns input error **2**. Preserve the raw file and issued `results.json`.

## 2. Administrative inspection report

The source [regions.csv](administration/regions.csv) and [inspections.csv](administration/inspections.csv) contain eight inspection rows. Exclude one outside-region row and two missing decisions. Five valid inspections remain, including two failures.

### Create a copy and install the domain skill

```text
python -c "from shutil import copytree; copytree('examples/first-report/administration','WORK_ADMIN')"
python -c "from pathlib import Path; Path('LAB_HOME').mkdir(exist_ok=True)"
python -B scripts/manage.py install --profile administration --project WORK_ADMIN --home LAB_HOME --runtime codex
python -B scripts/manage.py install --profile administration --project WORK_ADMIN --home LAB_HOME --runtime codex --apply
python -B -X utf8 scripts/data_report.py check WORK_ADMIN WORK_ADMIN/en --lang en --format brief
```

The first exit code is **1**, with `report.aggregate` and `report.conclusion`. In `WORK_ADMIN/en/report.md`, replace `2 of 8 valid inspections (25.00%)` with **`2 of 5 valid inspections (40.00%)`**. Name **Haesol and Onbit** as joint highest. Preserve Dalsaem's real zero, Garam's unavailable rate, and the correct `summary.csv` and `figure.svg`.

Run the same command again: exit code **0**. Remove `--format brief` for the JSON diagnostics; a correct report returns `[]`. Haesol and Onbit each have `1/2`, Dalsaem has `0/1`, and Garam has no denominator. Compute the total as `2/5`, rather than averaging region percentages.

## 3. Reuse, recovery and removal

- **Your own inputs:** Research JSON needs unique `id`, `alignment`, selected method `labels` and a confirmed plan. Administrative CSVs need the same headers and decision values shown above. Confirm the unit/population mapping first. The checker covers these schemas, not arbitrary document semantics or causal claims.
- **A second report:** Issue fresh research inputs and their plan to a new directory. Preserve the new report ID. For administration, pass the new source and report directories to the same command. Do not carry an earlier report's ID or evidence into a different plan.
- **Browser CSV:** The [offline CSV screen](../unit-audit/index.html) can explicitly export/import review settings. Confirm the metric/population and enter a new reported value. Changed or reordered headers are rejected. Exported settings contain no source rows or prior claim. That older screen is mainly Korean; this CLI walkthrough is provided in both languages.
- **Exit codes:** 0=supported checks match, 1=repair/review needed, 2=input/execution error. A deliberate error returning 1 is the expected diagnosis. For 2, check file paths, schema, plan and report ID. Choose a new output directory instead of overwriting an existing one.

```text
python -B scripts/manage.py status --project WORK_RESEARCH --home LAB_HOME --runtime codex
python -B scripts/manage.py uninstall --project WORK_RESEARCH --home LAB_HOME --runtime codex --skills minstar-research-review
python -B scripts/manage.py uninstall --project WORK_RESEARCH --home LAB_HOME --runtime codex --skills minstar-research-review --apply
```

For administration use project `WORK_ADMIN` and skill `minstar-admin-report`. Uninstall removes managed skill files and retains your report/source copies. To update, extract the new ZIP separately and preview the same install command with `--update`; preserve and reconcile local edits. See [support and maintenance](../../docs/support.md).
