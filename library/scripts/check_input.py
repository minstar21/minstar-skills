"""Inspect local input compatibility; never run a report check or rewrite data."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

from data_report import aggregate
from research_claims import plan_selection
from research_sources import audio_facts, ledger_facts, read_source


def inspect(path, plan=None, lang='ko'):
    if lang not in ('ko', 'en'):
        raise ValueError('lang must be ko or en.')
    path = Path(path)
    result = {'status': 'unsupported', 'scope': 'input compatibility only',
              'report_checked': False, 'commands': [], 'next': 'Use an explicit adapter and verify its mapping before checking the report.'}
    if path.is_dir():
        if plan:
            raise ValueError('--plan applies only to paired JSON input.')
        if not all((path / name).is_file() for name in ('regions.csv', 'inspections.csv')):
            return result
        aggregate(path, 'en')  # Reuse the actual supported schema and count rules.
        result.update(status='ready', kind='inspection-csv',
                      next='Provide the report bundle (summary.csv, figure.svg, report.md); check a copy.',
                      commands=[['python', 'scripts/data_report.py', 'check', str(path), 'REPORT_BUNDLE', '--lang', lang, '--format', 'brief']])
        return result
    if not path.is_file():
        raise ValueError('Input file or folder does not exist.')
    if path.suffix.lower() != '.json':
        return result
    data = read_source(path)
    result['source_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    if 'direct_full_text_panel' in data:
        if plan:
            raise ValueError('--plan applies only to paired JSON input.')
        if 'rows' in data:
            raise ValueError('Ambiguous input: both ledger and paired-row schemas present. Select the intended source explicitly.')
        ledger_facts(data)
        result.update(status='ready', kind='ledger-json', next='Check supported sample/progress claims; population progress needs its own source counts.',
                      commands=[['python', 'scripts/research_claims.py', 'ledger', str(path), 'REPORT.md', '--format', 'brief', '--lang', lang]])
    elif 'rows' in data:
        if not isinstance(data['rows'], list):
            raise ValueError('rows must be a JSON array.')
        # A generic table's "rows" property does not establish paired labels.
        native_rows = any(isinstance(row, dict) and {'id', 'alignment', 'labels'} <= row.keys()
                          for row in data['rows'])
        native_summary = any(isinstance(data.get(cohort), dict) and 'arms' in data[cohort]
                             for cohort in ('accepted', 'with_uncertain'))
        if not (plan or 'review_plan' in data or native_rows or native_summary):
            return result
        embedded = data.get('review_plan')
        selected = read_source(plan) if plan else embedded
        if selected is None:
            result.update(status='needs_plan', kind='paired-json',
                          next='Provide --plan with report_id, before, after and cohort from the study. Method order and cohort are not inferred.')
            return result
        selection = plan_selection(selected)
        if embedded is not None and embedded != selected:
            raise ValueError('Supplied plan differs from the embedded review_plan.')
        audio_facts(data, **selection)
        result.update(status='ready', kind='paired-json',
                      next='Keep the study plan and report ID together. Export to a new folder, then check its results.json and report.md.')
        if embedded is None:
            result['commands'] = [['python', 'scripts/research_export.py', str(path), 'DRAFT.md', 'NEW_FOLDER', '--plan', str(plan), '--lang', lang]]
        else:
            result['commands'] = [['python', 'scripts/research_claims.py', 'audio', str(path), 'REPORT.md', '--format', 'brief', '--lang', lang]]
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--plan', type=Path)
    parser.add_argument('--lang', choices=('ko', 'en'), default='ko', help='report/checker language; default ko')
    args = parser.parse_args(argv)
    try:
        result = inspect(args.source, args.plan, args.lang)
    except (OSError, ValueError, csv.Error) as error:
        result = {'status': 'invalid', 'report_checked': False, 'commands': [], 'next': str(error)}
    # Escaped JSON also works in Windows cp949 terminals with Unicode paths.
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0 if result['status'] == 'ready' else 2


if __name__ == '__main__':
    raise SystemExit(main())
