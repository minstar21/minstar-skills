"""Selective, conflict-aware skill snapshots. Python 3.10+, no network or packages."""
import argparse
import hashlib
import json
import os
import re
import shlex
import stat
import subprocess
import sys
import tempfile
from contextlib import contextmanager, nullcontext
from pathlib import Path, PurePosixPath
from types import SimpleNamespace

NAME = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
LOCK = '.minstar-skills.lock.json'
GUARD = '.minstar-skills.guard'
ROOT = Path(__file__).resolve().parents[1]


class Conflict(Exception):
    pass


def digest(data):
    return hashlib.sha256(data).hexdigest()


def linked(path):
    try:
        metadata = path.lstat()
    except FileNotFoundError:
        return False
    # lstat exposes this junction tag on Windows even before Path.is_junction
    # (Python 3.12). Other reparse points, such as cloud files, remain usable.
    return (stat.S_ISLNK(metadata.st_mode)
            or getattr(metadata, 'st_reparse_tag', 0) == 0xA0000003)  # IO_REPARSE_TAG_MOUNT_POINT


def safe(root, relative):
    p = PurePosixPath(relative)
    if not p.parts or p.is_absolute() or any(x in ('.', '..') or ':' in x or '\\' in x for x in p.parts):
        raise Conflict(f'Unsafe relative path: {relative}')
    root = Path(root).absolute()
    target = root.joinpath(*p.parts)
    current = target
    while True:
        if linked(current):
            raise Conflict(f'Linked path is not managed: {current}')
        if current == root:
            break
        current = current.parent
    if not target.resolve().is_relative_to(root.resolve()):
        raise Conflict(f'Path escapes destination: {target}')
    return target


def file_hash(path):
    if path.exists() and not path.is_file():
        raise Conflict(f'Expected a regular file: {path}')
    return digest(path.read_bytes()) if path.exists() else None


def allowed_record(relative, owner):
    if not isinstance(owner, str):
        return False
    p = PurePosixPath(relative).parts
    if owner.startswith('guidance:'):
        return relative in ('AGENTS.md', 'GEMINI.md', 'CLAUDE.md', '.codex/AGENTS.md', '.gemini/GEMINI.md', '.claude/CLAUDE.md')
    return (len(p) >= 4 and p[0] in ('.agents', '.claude') and p[1] == 'skills'
            and p[2] == owner and bool(NAME.fullmatch(owner)))


def read_state(base):
    if not Path(base).is_dir() or linked(Path(base)):
        raise Conflict('Destination must be an existing real directory')
    path = safe(base, LOCK)
    before = file_hash(path)
    if before is None:
        return {'schema_version': 1, 'files': {}}, before
    try:
        state = json.loads(path.read_text(encoding='utf-8'))
        if state['schema_version'] != 1 or not isinstance(state['files'], dict):
            raise ValueError('unsupported lock schema')
        for rel, item in state['files'].items():
            safe(base, rel)
            if not allowed_record(rel, item['owner']) or not re.fullmatch('[a-f0-9]{64}', item['sha256']):
                raise ValueError(f'invalid managed record {rel}')
        return state, before
    except (ValueError, KeyError, TypeError) as exc:
        raise Conflict(f'Invalid lock: {exc}') from exc


def version(repo):
    if not (repo / '.git').exists():
        manifest = safe(repo, 'RELEASE.json')
        if not manifest.exists():
            return 'unversioned'
        try:
            release = json.loads(manifest.read_text(encoding='utf-8'))
            commit = release['source_commit']
            if not isinstance(commit, str) or not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', commit):
                raise ValueError('expected a full source_commit SHA')
            if not isinstance(release['version'], str) or not release['version'].strip():
                raise ValueError('expected a release version')
            return commit
        except (KeyError, TypeError, ValueError) as exc:
            raise Conflict(f'Invalid RELEASE.json: {exc}') from exc
    try:
        result = subprocess.run(['git', '-C', str(repo), 'rev-parse', '--verify', '--quiet', 'HEAD'],
                                capture_output=True, text=True)
    except FileNotFoundError:
        return 'unversioned'
    if result.returncode == 0:
        return result.stdout.strip()
    return 'uncommitted' if result.returncode == 1 else 'unversioned'


def write_atomic(path, data):
    """Replace the directory entry, preserving other hardlink names unchanged."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, filename = tempfile.mkstemp(prefix='.minstar-', suffix='.tmp', dir=path.parent)
    temporary = Path(filename)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def skill_prefix(runtime):
    if runtime in ('shared', 'codex', 'gemini'):
        return '.agents/skills'
    if runtime == 'claude':
        return '.claude/skills'
    raise Conflict(f'Invalid runtime: {runtime}')


def make_plan(base, state, before, desired, owners, update=False, remove=False, prefix=None):
    changes, checks = [], {}
    lock_changed = False
    selected = {rel for rel, item in state['files'].items() if item['owner'] in owners
                and (prefix is None or rel.startswith(prefix + '/') or item['owner'].startswith('guidance:'))}
    for rel in sorted(set(desired) | set(selected)):
        target = safe(base, rel)
        actual = file_hash(target)
        checks[rel] = actual
        old = state['files'].get(rel)
        if old and actual != old['sha256']:
            raise Conflict(f'Managed file changed or missing; preserve and reconcile manually: {target}')
        if not old and actual is not None:
            raise Conflict(f'Existing unmanaged file is preserved: {target}')
        if rel in desired:
            data, owner, source, commit = desired[rel]
            wanted = digest(data)
            if old and actual != wanted and not update:
                raise Conflict(f'Library changed; review diff and repeat with --update: {target}')
            if actual != wanted:
                changes.append((rel, data))
            record = {'sha256': wanted, 'owner': owner, 'source': source, 'commit': commit}
            lock_changed |= old != record
            state['files'][rel] = record
        elif old and (remove or update):
            changes.append((rel, None))
            del state['files'][rel]
            lock_changed = True
        elif old:
            raise Conflict(f'Library removed a file; review and repeat with --update: {target}')
    return SimpleNamespace(base=Path(base).absolute(), state=state, before=before,
                           changes=changes, checks=checks, inherited_skills=[], lock_changed=lock_changed)


def build_plan(repo, profile, scope, runtime, project=None, home=None, update=False, guidance=(), selected=None):
    repo = Path(repo).absolute()
    # Codex and Gemini share the interoperable skill directory; aliases do not
    # create another copy or change the lock's ownership rules.
    prefix = skill_prefix(runtime)
    if selected is not None:
        if profile is not None:
            raise Conflict('Choose --profile or --skills, not both')
        if (not isinstance(selected, list) or not selected
                or not all(isinstance(n, str) and NAME.fullmatch(n) for n in selected)
                or len(selected) != len(set(selected))):
            raise Conflict('Specify distinct valid skill names')
        names = selected
        profile = 'common'
    else:
        profile = profile or 'core'
        if not isinstance(profile, str) or not NAME.fullmatch(profile):
            raise Conflict('Invalid profile name')
        try:
            profile_data = json.loads(safe(repo, f'profiles/{profile}.json').read_text(encoding='utf-8'))
            names = profile_data['skills']
            if (not isinstance(names, list) or not names
                    or not all(isinstance(n, str) and NAME.fullmatch(n) for n in names)
                    or len(names) != len(set(names))):
                raise ValueError('expected distinct valid skill names')
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise Conflict(f'Invalid profile: {profile}: {exc}') from exc
    if scope not in ('user', 'project'):
        raise Conflict('Invalid scope')
    if scope == 'project' and project is None:
        raise Conflict('--project is required for project scope')
    base = Path(home or Path.home()) if scope == 'user' else Path(project)
    state, before = read_state(base)
    desired, owners, inherited = {}, set(names), []
    commit = version(repo)
    for name in names:
        skill = safe(repo, f'skills/{name}')
        if not skill.is_dir() or not (skill / 'SKILL.md').is_file():
            raise Conflict(f'Missing skill: {name}')
        bundle = {}
        for path in sorted(skill.rglob('*')):
            suffix = path.relative_to(skill)
            if '__pycache__' in suffix.parts or path.suffix in ('.pyc', '.pyo'):
                continue
            relative = path.relative_to(repo).as_posix()
            safe(repo, relative)
            if path.is_file():
                bundle[f'{prefix}/{name}/{suffix.as_posix()}'] = (path.read_bytes(), name, relative, commit)
        if scope == 'project':
            user_home = Path(home) if home is not None else Path.home()
            user_skill = safe(user_home, f'{prefix}/{name}')
            if user_skill.exists() and (not user_skill.is_dir() or any(user_skill.iterdir())):
                project_skill = safe(base, f'{prefix}/{name}')
                project_content = project_skill.exists() and (not project_skill.is_dir() or any(project_skill.iterdir()))
                if project_content or any(rel.startswith(f'{prefix}/{name}/') for rel in state['files']):
                    raise Conflict(f'Both project and user skill exist; preserve both and reconcile manually: {project_skill}, {user_skill}')
                if not user_skill.is_dir():
                    raise Conflict(f'Existing user skill is not a directory; preserved: {user_skill}')
                # Compare the source bundle only; unrelated user cache files are ignored.
                for rel, (data, _, _, _) in bundle.items():
                    target = safe(user_home, rel)
                    if file_hash(target) != digest(data):
                        raise Conflict(f'Existing user skill differs from the library; preserved without a project duplicate: {target}')
                inherited.append(name)
                continue
        desired.update(bundle)
    project_agents_source = f'templates/projects/{profile}/AGENTS.md'
    if not safe(repo, project_agents_source).exists():
        project_agents_source = 'templates/projects/common/AGENTS.md'
    common_owner = state['files'].get('AGENTS.md', {}).get('owner')
    if (scope == 'project' and any(tool in guidance for tool in ('gemini', 'claude'))
            and 'codex' not in guidance
            and (not safe(base, 'AGENTS.md').is_file() or common_owner == 'guidance:common')):
        # A fresh Gemini/Claude project needs the imported common file too.
        # Include it in the same preview and conflict preflight, never overwrite
        # a project's existing instructions merely to add an adapter.
        owner = 'guidance:common'
        owners.add(owner)
        desired['AGENTS.md'] = (safe(repo, project_agents_source).read_bytes(),
                                owner, project_agents_source, commit)
    for tool in guidance:
        if tool not in ('codex', 'gemini', 'claude'):
            raise Conflict(f'Unknown guidance tool: {tool}')
        filename = {'codex': 'AGENTS.md', 'gemini': 'GEMINI.md', 'claude': 'CLAUDE.md'}[tool]
        relative = f'.{tool}/{filename}' if scope == 'user' else filename
        if scope == 'user':
            source = 'templates/global/common.md'
            data = safe(repo, source).read_bytes()
        elif tool == 'codex':
            source = project_agents_source
            data = safe(repo, source).read_bytes()
        else:
            source = f'templates/projects/common/{filename}'
            data = safe(repo, source).read_bytes()
        owner = f'guidance:{tool}'
        owners.add(owner)
        desired[relative] = (data, owner, source, commit)
    if scope == 'project' and any(tool in guidance for tool in ('gemini', 'claude')):
        if 'AGENTS.md' not in desired and not safe(base, 'AGENTS.md').is_file():
            raise Conflict('Project adapter needs a regular AGENTS.md common source')
    plan = make_plan(base, state, before, desired, owners, update=update, prefix=prefix)
    plan.inherited_skills = inherited
    plan.read_after_install = [str((user_home if name in inherited else plan.base).absolute()
                                   / prefix / name / 'SKILL.md') for name in names]
    return plan


def uninstall_plan(base, names, runtime=None):
    if not names or not all(NAME.fullmatch(n) for n in names):
        raise Conflict('Specify the exact skill names to uninstall')
    state, before = read_state(base)
    prefix = skill_prefix(runtime) if runtime else None
    return make_plan(base, state, before, {}, set(names), remove=True, prefix=prefix)


@contextmanager
def write_guard(base):
    # Keep the inode in place. Closing the descriptor releases the OS lock even
    # if the process exits, and waiting processes always see the same lock.
    path = safe(base, GUARD)
    with path.open('a+b') as stream:
        if stream.tell():
            raise Conflict(f'Existing nonempty guard file is preserved: {path}')
        try:
            if os.name == 'nt':
                import msvcrt
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise Conflict(f'Cannot acquire installation lock; retry after other operations finish: {path}') from exc
        yield


def apply_plan(plan):
    with write_guard(plan.base) if plan.lock_changed else nullcontext():
        apply_checked(plan)


def apply_checked(plan):
    if file_hash(safe(plan.base, LOCK)) != plan.before:
        raise Conflict('Lock changed after planning; rerun the command')
    for rel, expected in plan.checks.items():
        if file_hash(safe(plan.base, rel)) != expected:
            raise Conflict(f'File changed after planning: {rel}')
    if not plan.lock_changed:
        return
    backups = {}
    lock_path = safe(plan.base, LOCK)
    backups[LOCK] = lock_path.read_bytes() if lock_path.exists() else None
    try:
        for rel, data in plan.changes:
            path = safe(plan.base, rel)
            backups[rel] = path.read_bytes() if path.exists() else None
            if data is None:
                path.unlink()
            else:
                write_atomic(path, data)
        write_atomic(lock_path, (json.dumps(plan.state, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    except OSError:
        for rel, data in reversed(list(backups.items())):
            path = safe(plan.base, rel)
            if data is None:
                path.unlink(missing_ok=True)
            else:
                write_atomic(path, data)
        raise
    # Files and lock are committed. Remove only empty ancestors of removed
    # managed skill files; never recurse through unrelated user directories.
    emptied = set()
    for rel, data in plan.changes:
        parts = PurePosixPath(rel).parts
        if data is None and len(parts) >= 4 and parts[:2] in (('.agents', 'skills'), ('.claude', 'skills')):
            parent = PurePosixPath(rel).parent
            while len(parent.parts) >= 3:
                emptied.add(parent.as_posix())
                parent = parent.parent
    for rel in sorted(emptied, key=lambda p: len(PurePosixPath(p).parts), reverse=True):
        try:
            safe(plan.base, rel).rmdir()
        except (OSError, Conflict):
            pass  # Nonempty, linked or inaccessible directories are preserved.


def validate(repo=ROOT):
    errors, count = [], 0
    for skill in sorted((repo / 'skills').iterdir()):
        if not skill.is_dir():
            continue
        count += 1
        try:
            text = (skill / 'SKILL.md').read_text(encoding='utf-8')
            match = re.match(r'\A---\r?\n(.*?)\r?\n---\r?\n', text, re.S)
            if not match:
                raise ValueError('missing frontmatter')
            front = match.group(1)
            name = re.search(r'^name:\s*([a-z0-9-]+)\s*$', front, re.M)
            desc = re.search(r'^description:\s*(.+)$', front, re.M)
            if not name or name[1] != skill.name or len(skill.name) > 64 or not NAME.fullmatch(skill.name):
                raise ValueError('invalid name')
            if not desc or not 1 <= len(desc[1].strip().strip('"\'')) <= 1024:
                raise ValueError('invalid description')
            for link in re.findall(r'\]\(([^)]+)\)', text):
                if '://' not in link and not link.startswith('#') and not (skill / link.split('#')[0]).is_file():
                    raise ValueError(f'broken reference: {link}')
            for file in skill.rglob('*'):
                safe(repo, file.relative_to(repo).as_posix())
        except (OSError, ValueError, Conflict) as exc:
            errors.append(f'{skill.name}: {exc}')
    for profile in sorted((repo / 'profiles').glob('*.json')):
        try:
            data = json.loads(profile.read_text(encoding='utf-8'))
            if not data['skills'] or len(data['skills']) != len(set(data['skills'])):
                raise ValueError('empty or repeated skills')
            for name in data['skills']:
                if not NAME.fullmatch(name) or not (repo / 'skills' / name / 'SKILL.md').is_file():
                    raise ValueError(f'missing skill: {name}')
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f'{profile.name}: {exc}')
    if (repo / 'catalog/tasks.json').exists():
        try:
            selection_catalog(repo)
        except (Conflict, OSError) as exc:
            errors.append(f'catalog/tasks.json: {exc}')
    return count, errors


def selection_catalog_from_files(files):
    """Resolve task selectors from a snapshot; never inspect a working tree."""
    def read(name):
        value = files[name]
        return value.decode('utf-8-sig') if isinstance(value, bytes) else value
    try:
        tasks = json.loads(read('catalog/tasks.json'))
        result = {}
        for task, selector in tasks.items():
            profile = selector['profile']
            if not NAME.fullmatch(task) or not NAME.fullmatch(profile):
                raise ValueError('invalid task or profile name')
            source = json.loads(read(f'profiles/{profile}.json'))
            names = selector.get('skills', source['skills'])
            if (not names or len(set(names)) != len(names)
                    or not all(NAME.fullmatch(name) and name in source['skills'] for name in names)):
                raise ValueError(f'invalid selection for {task}')
            reasons, titles, summaries = {}, {}, {}
            for name in names:
                text = read(f'skills/{name}/SKILL.md')
                front = re.match(r'\A---\r?\n(.*?)\r?\n---\r?\n', text, re.S)
                desc = re.search(r'^description:\s*(.+)$', front[1], re.M) if front else None
                if not desc:
                    raise ValueError(f'missing description: {name}')
                reasons[name] = desc[1].strip().strip('"\'')
                heading = re.search(r'^#\s+(.+)$', text, re.M)
                titles[name] = heading[1].strip() if heading else name
                try:
                    interface = read(f'skills/{name}/agents/openai.yaml')
                except (KeyError, FileNotFoundError):
                    interface = ''
                summary = re.search(r'^\s+short_description:\s*(.+)$', interface, re.M)
                summaries[name] = summary[1].strip().strip('"\'') if summary else reasons[name]
            description = selector.get('description', source['description'])
            if not isinstance(description, str) or not description.strip():
                raise ValueError(f'missing task description: {task}')
            result[task] = {'profile': profile, 'description': description,
                            'skills': names, 'reasons': reasons, 'titles': titles, 'summaries': summaries}
        return result
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        raise Conflict(f'Invalid task catalog: {exc}') from exc


def selection_catalog(repo=ROOT):
    class Snapshot:
        def __getitem__(self, name):
            return safe(repo, name).read_bytes()
    return selection_catalog_from_files(Snapshot())


def quote_command(argv, shell='powershell'):
    if shell == 'posix':
        return shlex.join(argv)
    return '& ' + ' '.join("'" + part.replace("'", "''") + "'" for part in argv)


def choose(repo, task, runtime, project, selected=None, shell='powershell'):
    catalog = selection_catalog(repo)
    if task not in catalog:
        raise Conflict('Choose --task from: ' + ', '.join(catalog))
    row = catalog[task]
    names = row['skills'] if selected is None else selected
    if (not names or len(names) != len(set(names))
            or not all(name in row['skills'] for name in names)):
        raise Conflict('--skills must be distinct exact names from the chosen task recommendation')
    base = Path(project).absolute()
    if not base.is_dir() or linked(base):
        raise Conflict('Project must be an existing real directory')
    prefix = skill_prefix(runtime)
    argv = [sys.executable, str(Path(repo).absolute() / 'scripts/manage.py'), 'install',
            '--scope', 'project', '--runtime', runtime, '--project', str(base), '--skills', *names]
    return {'task': task, 'profile': row['profile'], 'skills': names,
            'reasons': {name: row['reasons'][name] for name in names},
            'titles': {name: row['titles'][name] for name in names},
            'summaries': {name: row['summaries'][name] for name in names},
            'destination': str(base / prefix), 'apply': False, 'argv': argv,
            'shell': shell, 'preview_command': quote_command(argv, shell),
            'next': 'Run the preview, inspect its file plan, then append --apply. After install exits 0, read its read_after_install entries to continue the project task.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('action', choices=['install', 'status', 'uninstall', 'validate', 'choose'])
    parser.add_argument('--task', help='choose: research, administration, data, software, report, review, maintenance, design')
    parser.add_argument('--shell', choices=['powershell', 'posix'], default='powershell', help='Shell used for the choose command preview')
    parser.add_argument('--profile', help='Named profile; defaults to core when --skills is omitted')
    parser.add_argument('--scope', choices=['user', 'project'], default='project')
    parser.add_argument('--runtime', choices=['shared', 'codex', 'gemini', 'claude'],
                        help='codex/gemini share .agents/skills; claude uses .claude/skills. '
                             'Install defaults to shared. Uninstall defaults to all installed copies.')
    parser.add_argument('--project', type=Path)
    parser.add_argument('--home', type=Path, help='Explicit home for tests or a portable environment')
    parser.add_argument('--guidance', nargs='*', choices=['codex', 'gemini', 'claude'], default=[])
    parser.add_argument('--skills', nargs='+', help='Exact skill names to install or uninstall; install excludes --profile')
    parser.add_argument('--update', action='store_true')
    parser.add_argument('--apply', action='store_true', help='Apply the printed plan; default is read-only')
    args = parser.parse_args()
    try:
        if args.task is not None and args.action != 'choose':
            raise Conflict('--task is only supported by choose; use --profile or --skills for install')
        if args.action == 'validate':
            count, errors = validate()
            print(json.dumps({'skills': count, 'errors': errors}, ensure_ascii=False, indent=2))
            return 1 if errors else 0
        if args.scope == 'project' and args.project is None:
            raise Conflict('--project is required for project scope')
        if args.action == 'choose':
            if args.scope != 'project' or args.apply or args.update or args.profile or args.guidance or args.home:
                raise Conflict('choose is a read-only project recommendation; use install for scope, guidance or updates')
            print(json.dumps(choose(ROOT, args.task, args.runtime or 'codex', args.project,
                                    args.skills, args.shell), ensure_ascii=False, indent=2))
            return 0
        base = args.home or Path.home() if args.scope == 'user' else args.project
        if args.action == 'status':
            state, _ = read_state(base)
            rows = []
            drift = False
            for rel, item in sorted(state['files'].items()):
                actual = file_hash(safe(base, rel))
                status = 'ok' if actual == item['sha256'] else ('missing' if actual is None else 'modified')
                drift |= status != 'ok'
                rows.append({'path': rel, 'status': status, 'owner': item['owner'], 'commit': item.get('commit')})
            print(json.dumps(rows, ensure_ascii=False, indent=2))
            return 1 if drift else 0
        plan = (uninstall_plan(base, args.skills, args.runtime) if args.action == 'uninstall' else
                build_plan(ROOT, args.profile, args.scope, args.runtime or 'shared', args.project, args.home, args.update, args.guidance, selected=args.skills))
        print(json.dumps({'destination': str(plan.base), 'apply': args.apply,
                          'inherited_skills': plan.inherited_skills,
                          **({'read_after_install': plan.read_after_install} if args.action == 'install' else {}),
                          'lock_changed': plan.lock_changed,
                          'changes': [{'path': rel, 'operation': 'remove' if data is None else 'write'} for rel, data in plan.changes]}, ensure_ascii=False, indent=2))
        if args.apply:
            apply_plan(plan)
        return 0
    except (Conflict, OSError) as exc:
        print(f'Conflict: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    raise SystemExit(main())

