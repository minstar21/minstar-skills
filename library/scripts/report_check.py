"""Check a report against local research JSON or explicitly mapped inspection CSV."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys
import subprocess
import tempfile

import data_report
from data_report_claims import diagnostic_result, normalize, report_diagnostics
import research_claims
from report_mapping import read_mapped_csv
from research_export import export_audio_text
from research_sources import parse_source, print_status, read_source


def research(args, work):
    payload = read_source(args.source)
    if 'review_plan' in payload:
        if args.plan:
            research_claims.plan_selection(payload['review_plan'])
            supplied = read_source(args.plan)
            supplied.setdefault('report_id', payload['review_plan']['report_id'])
            if supplied != payload['review_plan']:
                raise ValueError('Supplied plan differs from the issued review_plan.')
        source, report = args.source, args.report
    else:
        if not args.plan:
            raise ValueError('Raw research results require --plan from the study.')
        pair = work / 'issued'
        export_audio_text(args.source.read_bytes().decode('utf-8'),
                          args.report.read_bytes().decode('utf-8'), read_source(args.plan), pair)
        source, report = pair / 'results.json', pair / 'report.md'
    return research_claims.main(['audio', str(source), str(report),
                                 '--lang', args.lang, '--format', args.format])


def source_facts(counts, total):
    highest = max((row.rate for _, row in counts.values() if row.rate is not None), default=None)
    return {'valid': total.valid, 'failed': total.failed,
            'rate': data_report.percent(total.rate) if total.rate is not None else None,
            'highest': [name for name, row in counts.values() if highest is not None and row.rate == highest],
            'groups': [{'code': code, 'name': name, 'valid': row.valid, 'failed': row.failed,
                        'rate': data_report.percent(row.rate) if row.rate is not None else None}
                       for code, (name, row) in counts.items()]}


def administration(args):
    before = verification_fingerprint(args) if args.format == "summary" else None
    receipt = None
    if args.preview_sha256 and (not args.mapping or args.source.is_dir()):
        raise ValueError('--preview-sha256 requires a CSV and --mapping')
    if args.source.is_dir():
        if args.mapping:
            raise ValueError('--mapping is only for a raw CSV file.')
        counts, total = data_report.aggregate(args.source, args.lang)
    else:
        if not args.mapping:
            raise ValueError('Raw CSV requires --mapping with explicit columns, regions and statuses.')
        if args.preview_sha256:
            source_hash, mapping_hash = args.preview_sha256
            mapping_bytes = args.mapping.read_bytes()
            if hashlib.sha256(mapping_bytes).hexdigest() != mapping_hash:
                raise ValueError('선택한 매핑과 다릅니다. 저장한 매핑 경로를 확인하세요.'
                                 if args.lang == 'ko' else 'Mapping differs from preview. Check the saved mapping path.')
            mapping = parse_source(mapping_bytes.decode('utf-8'))
        else:
            mapping = read_source(args.mapping)
        receipt, regions, seen, statuses = read_mapped_csv(args.source, mapping)
        if args.preview_sha256 and receipt['source_sha256'] != source_hash:
            raise ValueError('선택한 원장과 다릅니다. CSV 경로를 확인하세요.'
                             if args.lang == 'ko' else 'Records differ from preview. Check the CSV path.')
        if receipt['input_record_count'] and not receipt['record_count']:
            raise ValueError('모든 행이 제외됐습니다. 대상과 필터를 확인하세요.'
                             if args.lang == 'ko' else 'All rows were excluded. Review the population and filters.')
        names_by_code = {names['code']: (names['ko'], names['en']) for names in regions.values()}
        records = ((regions[region]['code'], statuses[status]) for region, status in seen.values())
        counts, total = data_report.aggregate_rows(names_by_code, records, args.lang)
    bundle = args.report.is_dir()
    expected = data_report.artifacts(counts, total, args.lang) if bundle else None
    observed = data_report.load_bundle(args.report) if bundle else None
    text = observed['report.md'] if bundle else args.report.read_text(encoding='utf-8-sig')
    conclusions = {}
    canonical = expected['report.md'] if bundle else data_report.report_paragraph(counts, total, args.lang)
    # Generated names can contain ambiguous list delimiters; retain the exact-text shortcut.
    details = (diagnostic_result([], [], []) if normalize(text) == normalize(canonical) else
               report_diagnostics(text, counts, total, args.lang, data_report.percent, conclusions))
    marks = {}
    if bundle:
        other_errors = data_report.validate_assets(expected, observed, marks)
        details = diagnostic_result(details['errors'], other_errors + details['calculation_errors'],
                                    details['unsupported'])
    if args.format == 'status':
        print_status('bundle' if bundle else 'report-text', details['status'], details['exit_code'], details['complete'])
        return details['exit_code']
    # The legacy parser list remains available through data_report.report_errors.
    # Public diagnostics identify unknown prose explicitly instead of calling it a false conclusion.
    details['errors'] = details['calculation_errors'] + (['report.unsupported'] if details['unsupported'] else [])
    action = ('correct_flagged_errors_and_review_unsupported' if details['calculation_errors'] and details['unsupported']
              else 'correct_flagged_errors' if details['calculation_errors']
              else 'review_unsupported_clauses' if details['unsupported'] else 'review_checked_scope')
    result = {'scope': 'bundle' if bundle else 'report-text', 'charts_checked': bundle,
              'summary_checked': bundle, 'mapping': receipt, **details, 'next_action': action,
              'facts': source_facts(counts, total)}
    if conclusions.get('aggregate_clauses'):
        result['aggregate_clauses'] = conclusions['aggregate_clauses']
    if args.format == 'summary':
        if verification_fingerprint(args) != before:
            raise ValueError('Inputs changed during check; verification receipt not issued.')
        result.pop('mapping')
        result['fingerprint'] = before
        if receipt:
            result['rows'] = {key: receipt[name] for key, name in (
                ('input', 'input_record_count'), ('selected', 'record_count'),
                ('excluded', 'excluded_record_count'), ('unique_ids', 'unique_ids'))}
        print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
    elif args.format == 'json':
        print(json.dumps(result, ensure_ascii=False))
    else:
        if receipt is not None:
            print_mapping(receipt, args.lang)
        print(('[범위] 보고문·집계표·차트 검산' if bundle else '[범위] 보고문 검산 · 집계표·차트 미검사')
              if args.lang == 'ko' else
              ('[Scope] Report text, summary table and chart checked.' if bundle else
               '[Scope] Report text checked; summary table and chart not checked.'))
        if details['calculation_errors']:
            print('[계산 오류]' if args.lang == 'ko' else '[Calculation error]')
            issues = data_report.explain_errors(details['calculation_errors'], counts, args.lang,
                                                expected, observed, marks)
            data_report.print_brief(issues, args.lang,
                                   data_report.report_sentences(counts, total, args.lang), conclusions)
        if details['unsupported']:
            print('[해석 미지원] 아래 구절·누락 항목을 별도로 검토하세요.' if args.lang == 'ko' else
                  '[Unsupported] Review the clauses or missing claims below separately.')
            for item in details['unsupported']:
                if 'clause' in item:
                    print(f"  clause {item['clause']}: {item['text']}")
                else:
                    print(f"  missing: {item['missing']}")
        if result['status'] == 'match':
            print('[일치] 지원 항목이 원자료와 일치합니다.' if args.lang == 'ko' else
                  '[Match] Supported claims agree with the records.')
    return details['exit_code']


def print_mapping(receipt, lang):
    if lang == 'ko':
        print(f"[범위] 입력 {receipt['input_record_count']}행 · 선택 {receipt['record_count']}행 · "
              f"제외 {receipt['excluded_record_count']}행 · 고유 ID {receipt['unique_ids']}개")
    else:
        print(f"[Scope] {receipt['input_record_count']} input rows · {receipt['record_count']} selected · "
              f"{receipt['excluded_record_count']} excluded · {receipt['unique_ids']} unique IDs")


def verification_fingerprint(args):
    files = {}
    for label, path, names in (('source', args.source, ('regions.csv', 'inspections.csv')),
                                ('report', args.report, data_report.FILES)):
        selected = [(name, path / name) for name in names] if path.is_dir() else [('file', path)]
        files[label] = {name: hashlib.sha256(item.read_bytes()).hexdigest() for name, item in selected}
    if args.mapping:
        files['mapping'] = hashlib.sha256(args.mapping.read_bytes()).hexdigest()
    payload = json.dumps({'kind': 'table', 'lang': args.lang, 'files': files}, sort_keys=True)
    return hashlib.sha256(payload.encode('utf-8')).hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(dest='kind', required=True)
    for kind in ('research', 'table'):
        command = commands.add_parser(kind, aliases=['admin'] if kind == 'table' else [], allow_abbrev=False)
        command.add_argument('source', type=Path)
        command.add_argument('report', type=Path, help='report copy; table also accepts a native report bundle')
        command.add_argument('--plan' if kind == 'research' else '--mapping', type=Path)
        if kind == 'table':
            command.add_argument('--preview-sha256', nargs=2, metavar=('CSV', 'MAPPING'),
                                 help='verify the selected CSV and mapping bytes')
        command.add_argument('--lang', choices=('ko', 'en'), default='ko')
        formats = ['brief', 'json', 'status'] + (['summary'] if kind == 'table' else [])
        command.add_argument('--format', choices=formats, default='brief',
                             help='status returns only scope, status, exit_code and complete')
        command.add_argument('--on-match', nargs=argparse.REMAINDER,
                             help='run this explicit local argv only after exit 0; must be last (no shell)')
    args = parser.parse_args(argv)
    if args.on_match == []:
        parser.error('--on-match requires a local command')
    if args.format == 'status' and args.on_match:
        parser.error('--format status cannot include completion command output')
    try:
        if args.kind == 'research':
            with tempfile.TemporaryDirectory(prefix='minstar-report-check-') as temporary:
                code = research(args, Path(temporary))
        else:
            code = administration(args)
        if code == 0 and args.on_match:
            # Only explicit caller argv is executable; report/mapping data never is.
            sys.stdout.flush()
            try:
                subprocess.run(args.on_match, check=True)
            except (OSError, subprocess.CalledProcessError) as error:
                reason = f'exit {error.returncode}' if isinstance(error, subprocess.CalledProcessError) else type(error).__name__
                print(f'Completion command failed: {reason}', file=sys.stderr)
                return 2
        return code
    except (OSError, ValueError, csv.Error) as error:
        if args.format == 'status':
            print_status('research' if args.kind == 'research' else 'table', 'invalid_input', 2, False)
        else:
            print(str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    # JSON and diagnostics remain usable with Unicode paths on Windows pipes.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    raise SystemExit(main())
