# User guide

[Practice without your own data](../README.en.md#practice-without-your-own-materials-a-monthly-report-from-a-work-table) · [한국어](user-guide.md)

With a goal and source files, [start your current task directly](../README.en.md#start-with-your-own-materials). Use your existing project and materials; FIRST_WORK and practice files are optional.

The folder preparation and progress table below apply when practicing without your own data or running installation commands. Reading supplied skill bodies for the current conversation does not require Python setup or copying them into the project. See the [selection reference](choose-skills.md#english) for installation options.

## Folders and terminal

A folder holds files; its path is its address. A terminal runs a pasted command when you press Enter.

1. Right-click the ZIP → **Extract All**. Open the folder containing `README.md`, `scripts` and `skills`: your library folder.
2. For example, library `C:\work\minstar` has work folder `C:\work\minstar\FIRST_WORK`. You do not need that exact example address.
3. In the library folder, right-click an empty area → **New → Folder**, name it `FIRST_WORK`, and copy the two README sample files into it.
4. Return to the library folder. Click File Explorer's address bar, type `powershell`, and press Enter.
5. Run `python --version`. The maintained test environment is Windows x64 with Python 3.12.12. See [support](support.md) for other environments.

If Python is not found or the Microsoft Store opens, check installation and PATH. Follow institutional policy on managed computers; on personal Windows computers use the [official Python downloads](https://www.python.org/downloads/windows/), check the PATH option and reopen the terminal. The walkthrough was tested with Python already installed.

## Expected progress

| Step | Expected observation | Next action |
|---|---|---|
| Prepare files | `work.csv`, `brief.md` inside `FIRST_WORK` | Preview installation from the library folder |
| Preview | Correct `destination`, `apply: false` | Apply if paths are correct |
| Status | Installed files have `status: ok` | Have the AI read the installed skill and work |
| First output | `FIRST_WORK/report.md` | Compare figures, owners and next tasks with sources |

`read_after_install` means **the instruction-file path for your AI to read**. The README prompt includes the representative task's installed path. Provide it directly if discovery fails. `apply: true` alone is not success: check errors, successful exit and status output.

## Use your own materials

Use the [own-materials request in README](../README.en.md#start-with-your-own-materials). Change the sources and requested output for a research memo, administrative handoff or code task. Do not carry practice filenames, folders or forms into an unrelated project. Distinguish reading a supplied body from installing a persistent project copy.

Open the actual output and check key figures, evidence and next tasks. Inspect final PDF/print preview when a page limit applies. Use the [optional checker](report-check.md) only for supported numerical checks; do not reuse an unrelated CSV mapping unchanged.

Fix one-off typos in the output. Explicitly name lasting project changes, changes and withdrawals; see [rule maintenance](../skills/minstar-skill-update/SKILL.md).

## Finish and reuse

Open the requested output and check required items, numerical evidence and remaining questions. Leave unverified items visibly pending. A duplicate handoff report or memory file is not required to finish the task.

For the next task, give new sources, the goal and output filename. Reuse installed project files. If you only read supplied bodies in the previous conversation, provide their library or instruction paths again in a new conversation.

> Project: [path]. Read existing project guidance and [needed skill body path]. Use [new sources] to create [this output]. Reuse previous results only where evidence and conditions remain unchanged. Preserve sources and other projects.

If a lasting correction was saved, have the new conversation read it. Use the same project, host and home for [status, update and removal](choose-skills.md#상태갱신제거). Old ZIPs do not update automatically.

## Troubleshooting

| Symptom | Check |
|---|---|
| Cannot find `scripts/manage.py` | Run from the folder containing `scripts` and `README.md` |
| Project folder missing | Create `FIRST_WORK`; quote other paths that contain spaces |
| Invalid skill or arguments | Exact IDs, space-separated names; see [options](choose-skills.md#english) |
| Modified-file conflict | Preserve local edits and compare with upstream; do not bypass by deleting locks |
| AI ignores installed skill | Give the installed body path and ask it to read and continue the actual task |
| Download returns 404 | Check private repository permission and asset availability |
| Command fails | Stop before the next command; inspect diagnostics and paths |

To check download integrity, compare the release's `SHA256SUMS` with `Get-FileHash .\minstar-agent-skills.zip -Algorithm SHA256` in the download folder. A hash identifies the file; stop and investigate a mismatch.

For feedback, include release, Python/host version, command, diagnostic and a small synthetic input. Exclude personal data, credentials and institutional sources. A real private [security-reporting route](../SECURITY.md) remains required before public release.

[Skill roles](skill-map.md) · [Install/update/remove options](choose-skills.md#english) · [Support](support.md) · [Public readiness](public-readiness.md)
