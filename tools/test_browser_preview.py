"""Optional Windows browser regression. Requires Playwright, Chrome and PowerShell 7."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

from playwright.sync_api import expect, sync_playwright

LIB = Path(__file__).resolve().parents[1] / "library"


def run_language(page, lang, folder):
    folder.mkdir()
    records = folder / "records.csv"
    mapping = folder / "my mapping.json"
    report = folder / "copy.md"
    data = b"id,group,status,batch\r\n1,X,pending,keep\r\n2,X,pass,out\r\n"
    records.write_bytes(data)
    report.write_text(
        "기준표에 속한 전체 지역에서 유효 판정이 없어 부적합률을 계산할 수 없다. X에서는 유효 판정이 없어 부적합률을 계산할 수 없다."
        if lang == "ko" else
        "Across the listed regions, the overall failure rate is unavailable because no inspections had a valid result. X had no valid inspections, so their rates are unavailable.",
        encoding="utf8")
    draft_bytes = report.read_bytes()
    page.goto((LIB / "START.html").as_uri())
    page.locator("#language").select_option(lang)
    def control(name):
        return page.locator("#csv-" + name)

    def preview():
        control("confirm").check()
        control("preview").focus()
        control("preview").press("Enter")

    def command():
        for name, path in (("source-path", records), ("mapping-path", mapping), ("report-path", report)):
            control(name).fill(str(path))
        expect(control("copy")).to_be_enabled()
        return control("command").inner_text()

    def execute(cmd, code):
        result = subprocess.run(["pwsh", "-NoProfile", "-NonInteractive", "-Command",
                                 cmd + "\nexit $LASTEXITCODE"], cwd=LIB,
                                capture_output=True, encoding="utf8", timeout=25)
        assert result.returncode == code, (result.returncode, result.stdout, result.stderr)
        return result

    control("file").set_input_files(records)
    expect(control("controls")).to_be_visible()
    control("filter").select_option("batch")
    control("values").fill("keep")
    page.locator('select[data-status="pending"]').select_option("")
    page.locator('select[data-status="pass"]').select_option("pass")
    preview()
    expect(control("result")).to_contain_text("비율 미산출" if lang == "ko" else "Rate unavailable")
    with page.expect_download() as download:
        control("download").click()
    download.value.save_as(mapping)
    cmd = command()
    for path in (records, mapping):
        assert hashlib.sha256(path.read_bytes()).hexdigest() in cmd
    result = json.loads(execute(cmd, 0).stdout)
    assert result["status"] == "match" and result["facts"]["rate"] is None
    assert result["rows"] == {"input": 2, "selected": 1, "excluded": 1, "unique_ids": 1}
    other = folder / "other"
    other.mkdir()
    alternate = other / records.name
    alternate.write_bytes(data.replace(b"1,X", b"9,X"))
    control("source-path").fill(str(alternate))
    wrong = control("command").inner_text()
    error = execute(wrong, 2)
    assert ("CSV 경로" if lang == "ko" else "CSV path") in error.stderr
    control("status-only").check()
    hidden = execute(control("command").inner_text(), 2)
    assert json.loads(hidden.stdout) == {"scope":"table","status":"invalid_input","exit_code":2,"complete":False}
    assert not hidden.stderr
    control("status-only").uncheck()
    saved = mapping.read_bytes()
    mapping.write_bytes(saved + b" ")
    error = execute(cmd, 2)
    assert ("매핑 경로" if lang == "ko" else "mapping path") in error.stderr
    # Read an existing mapping with a BOM and CRLF. Do not hash a reconstructed JSON string.
    mapping.write_bytes(b"\xef\xbb\xbf" + saved.replace(b"\n", b"\r\n"))
    control("mapping").set_input_files(mapping)
    expect(control("id")).to_be_disabled()
    preview()
    assert json.loads(execute(command(), 0).stdout)["status"] == "match"

    excluded = other / "excluded.csv"
    excluded.write_bytes(data.replace(b",keep", b",out"))
    control("file").set_input_files(excluded)
    expect(control("confirm")).not_to_be_checked()
    expect(control("controls")).to_be_visible()
    preview()
    expect(control("result")).to_contain_text("모든 행이 제외" if lang == "ko" else "All rows were excluded")
    expect(control("copy")).to_be_disabled()
    expect(control("command")).to_be_empty()

    bad = other / "bad.json"
    bad.write_text('{"statuses":{},' + saved.decode()[1:], encoding="utf8")
    control("mapping").set_input_files(bad)
    expect(control("error")).to_contain_text("중복 키" if lang == "ko" else "Duplicate mapping key")
    expect(control("mapping")).to_be_focused()
    invalid_codes = json.loads(saved)
    invalid_codes["regions"]["Y"] = {**invalid_codes["regions"]["X"], "ko":"와이", "en":"Y"}
    bad.write_text(json.dumps(invalid_codes), encoding="utf8")
    control("file").set_input_files(records)
    control("mapping").set_input_files(bad)
    expect(control("controls")).to_be_visible()
    preview()
    expect(control("result")).to_contain_text("집단 코드" if lang == "ko" else "group codes")
    expect(control("copy")).to_be_disabled()
    control("mapping").set_input_files(mapping)
    expect(control("controls")).to_be_visible()
    preview()
    assert json.loads(execute(command(), 0).stdout)["status"] == "match"
    header = other / "header.csv"
    header.write_bytes(data.splitlines(keepends=True)[0])
    control("file").set_input_files(header)
    expect(control("controls")).to_be_visible()
    preview()
    expect(control("result")).to_contain_text("헤더만" if lang == "ko" else "Header only")
    control("source-path").fill(str(header))
    control("mapping-path").fill(str(mapping))
    control("report-path").fill(str(report))
    expect(control("copy")).to_be_enabled()
    header_result = json.loads(execute(control("command").inner_text(), 0).stdout)
    assert header_result["rows"]["input"] == 0 and header_result["facts"]["rate"] is None
    assert records.read_bytes() == data and report.read_bytes() == draft_bytes

    bad.write_text(json.dumps({**json.loads(saved), "encoding": None}), encoding="utf8")
    control("mapping").set_input_files(bad)
    expect(control("error")).to_contain_text("지원하지 않는 설정" if lang == "ko" else "Unsupported settings")
    expect(control("copy")).to_be_disabled()

    two_groups = other / "groups.csv"
    two_groups.write_bytes(data.replace(b"2,X", b"2,Y"))
    control("new").click()
    control("file").set_input_files(two_groups)
    expect(control("controls")).to_be_visible()
    page.locator('input[data-group="Y"]').uncheck()
    control("filter").select_option("group")
    control("values").fill("X\nY")
    page.locator('select[data-status="pending"]').select_option("")
    preview()
    expect(control("result")).to_contain_text("선택 1" if lang == "ko" else "Selected 1")
    with page.expect_download() as download:
        control("download").click()
    download.value.save_as(mapping)
    assert json.loads(mapping.read_bytes())["where"] == {"group": ["X"]}
    control("values").fill("Y")
    preview()
    expect(control("result")).to_contain_text("겹치지 않습니다" if lang == "ko" else "matches none")
    expect(control("copy")).to_be_disabled()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    print(lang, "passed: generated and saved mappings, CLI match, mismatches, empty scope, recovery, original bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chrome", default=str(Path(os.environ.get("PROGRAMFILES", "")) /
                                               "Google/Chrome/Application/chrome.exe"))
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.chrome)
        try:
            for language in ("ko", "en"):
                page = browser.new_page(viewport={"width":360,"height":800})
                run_language(page, language, Path(tmp) / language)
                page.close()
        finally:
            browser.close()
