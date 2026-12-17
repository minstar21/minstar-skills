"""Check a report against local research JSON or explicitly mapped inspection CSV."""
import argparse
import csv
import contextlib
import hashlib
import io
import json
from pathlib import Path
import sys
import subprocess
import tempfile

import data_report
from data_report_claims import diagnostic_result, normalize, report_diagnostics
import research_claims
from report_mapping import adapt_csv
from research_export import export_audio_text
from research_sources import read_source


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


def administration(args, work):
    receipt = None
    if args.source.is_dir():
        if args.mapping:
            raise ValueError('--mapping is only for a raw CSV file.')
        source = args.source
    else:
        if not args.mapping:
            raise ValueError('Raw CSV requires --mapping with explicit columns, regions and statuses.')
        source = work / 'mapped'
        receipt = adapt_csv(args.source, read_source(args.mapping), source)
    counts, total = data_report.aggregate(source, args.lang)
    bundle = args.report.is_dir()
    expected = data_report.artifacts(counts, total, args.lang) if bundle else None
    observed = data_report.load_bundle(args.report) if bundle else None
    text = observed['report.md'] if bundle else args.report.read_text(encoding='utf-8-sig')
    conclusions = {}
    canonical = data_report.report_paragraph(counts, total, args.lang)
    # Generated names can contain ambiguous list delimiters; retain the exact-text shortcut.
    details = (diagnostic_result([], [], []) if normalize(text) == normalize(canonical) else
               report_diagnostics(text, counts, total, args.lang, data_report.percent, conclusions))
    marks = {}
    if bundle:
        other_errors = [error for error in data_report.validate(expected, observed, counts, total,
                        args.lang, marks) if not error.startswith('report.')]
        details = diagnostic_result(details['errors'], other_errors + details['calculation_errors'],
                                    details['unsupported'])
    # The legacy parser list remains available through data_report.report_errors.
    # Public diagnostics identify unknown prose explicitly instead of calling it a false conclusion.
    details['errors'] = details['calculation_errors'] + (['report.unsupported'] if details['unsupported'] else [])
    action = ('correct_flagged_errors_and_review_unsupported' if details['calculation_errors'] and details['unsupported']
              else 'correct_flagged_errors' if details['calculation_errors']
              else 'review_unsupported_clauses' if details['unsupported'] else 'submit_checked_report')
    result = {'scope': 'bundle' if bundle else 'report-text', 'charts_checked': bundle,
              'summary_checked': bundle, 'mapping': receipt, **details, 'next_action': action,
              'facts': source_facts(counts, total)}
    if args.format == 'json':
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
            print('[]')
            print('[다음 단계] 확인한 보고서를 그대로 제출하고 근거는 제출 기록에 적으세요.' if args.lang == 'ko' else
                  '[Next] Submit the checked report as it is; keep supporting evidence in the submission record.')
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


def verification_summary(args, work):
    before = verification_fingerprint(args)
    output = io.StringIO()
    args.format = 'json'
    try:
        with contextlib.redirect_stdout(output):
            code = administration(args, work)
    finally:
        args.format = 'summary'
    if code not in (0, 1, 2):
        return code
    if verification_fingerprint(args) != before:
        raise ValueError('Inputs changed during check; verification receipt not issued.')
    details = json.loads(output.getvalue())
    bundle = args.report.is_dir()
    result = {'scope': 'bundle' if bundle else 'report-text', 'exit_code': code,
              'summary_checked': bundle, 'charts_checked': bundle,
              'errors': details['errors'] if isinstance(details, dict) else details,
              'fingerprint': before}
    if isinstance(details, dict):
        result.update({key: details[key] for key in
                       ('status', 'complete', 'calculation_errors', 'unsupported', 'next_action', 'facts') if key in details})
    mapping = details.get('mapping') if isinstance(details, dict) else None
    if mapping:
        result['rows'] = {key: mapping[name] for key, name in (
            ('input', 'input_record_count'), ('selected', 'record_count'),
            ('excluded', 'excluded_record_count'), ('unique_ids', 'unique_ids'))}
    print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
    return code


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(dest='kind', required=True)
    for kind in ('research', 'table'):
        command = commands.add_parser(kind, aliases=['admin'] if kind == 'table' else [], allow_abbrev=False)
        command.add_argument('source', type=Path)
        command.add_argument('report', type=Path, help='report copy; table also accepts a native report bundle')
        command.add_argument('--plan' if kind == 'research' else '--mapping', type=Path)
        command.add_argument('--lang', choices=('ko', 'en'), default='ko')
        command.add_argument('--format', choices=('brief', 'json', 'summary') if kind == 'table'
                            else ('brief', 'json'), default='brief')
        command.add_argument('--on-match', nargs=argparse.REMAINDER,
                             help='run this explicit local argv only after exit 0; must be last (no shell)')
    args = parser.parse_args(argv)
    if args.on_match == []:
        parser.error('--on-match requires a local command')
    try:
        with tempfile.TemporaryDirectory(prefix='minstar-report-check-') as temporary:
            operation = (verification_summary if args.format == 'summary' else
                         research if args.kind == 'research' else administration)
            code = operation(args, Path(temporary))
        if code == 0 and args.on_match:
            # Only explicit caller argv is executable; report/mapping data never is.
            sys.stdout.flush()
            try:
                subprocess.run(args.on_match, check=True)
            except (OSError, subprocess.CalledProcessError) as error:
                print(f'Completion command failed: {error}', file=sys.stderr)
                return 2
        return code
    except (OSError, ValueError, csv.Error) as error:
        print(str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    # JSON and diagnostics remain usable with Unicode paths on Windows pipes.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    raise SystemExit(main())
