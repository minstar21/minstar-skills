"use strict";

const headers = {
  research: ["visit_id", "person_id", "positive"],
  admin: ["application_id", "eligible", "completed"]
};

function parseCSV(source) {
  const text = source.replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n");
  const rows = [];
  let row = [], field = "", quoted = false, closed = false;
  function finishField() {
    row.push(field.trim());
    field = "";
    closed = false;
  }
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (quoted) {
      if (ch !== '"') field += ch;
      else if (text[i + 1] === '"') { field += '"'; i++; }
      else { quoted = false; closed = true; }
    } else if (ch === ",") finishField();
    else if (ch === "\n") {
      finishField();
      rows.push(row);
      row = [];
    } else if (ch === '"' && !field && !closed) quoted = true;
    else if (ch === '"' || closed) throw Error("CSV 따옴표 형식을 확인하세요.");
    else field += ch;
  }
  if (quoted) throw Error("CSV 따옴표가 닫히지 않았습니다.");
  if (field || row.length || closed) { finishField(); rows.push(row); }
  if (!rows.length) throw Error("CSV가 비어 있습니다.");
  const keys = rows.shift();
  if (keys.some(k => !k) || new Set(keys).size !== keys.length)
    throw Error("CSV 열 이름은 비어 있거나 중복될 수 없습니다.");
  if (!rows.length) throw Error("열 이름 아래에 데이터 레코드가 한 건 이상 필요합니다.");
  const widthError = rows.findIndex(r => r.length !== keys.length);
  if (widthError >= 0)
    throw Error("자료 레코드 " + (widthError + 1) + "의 열이 " + rows[widthError].length + "개입니다. 첫 행과 같은 " + keys.length + "개인지 확인하세요.");
  return { keys, rows };
}

function audit(source, metric, claim, columns) {
  return auditRows(parseCSV(source), metric, claim, columns);
}

function auditRows({keys, rows}, metric, claim, columns) {
  if (!["people", "visits", "eligible", "applications", "unknown"].includes(metric))
    throw Error("지원하는 지표를 선택하세요.");
  if (metric === "unknown") return {status:"insufficient", message:"보고서의 집계 단위와 대상 집단을 확인하세요."};
  const research = ["people","visits"].includes(metric);
  const mapping = columns || headers[research ? "research" : "admin"];
  if (mapping.length !== 3 || new Set(mapping).size !== 3 || mapping.some(k => !keys.includes(k)))
    throw Error("서로 다른 원자료 열 세 개를 지정하세요.");
  const value = String(claim).trim();
  const match = /^(\d+)\s*\/\s*(\d+)$/.exec(value);
  const percent = /^(\d+)(?:\.(\d{1,2}))?\s*%$/.exec(value);
  if (!match && !percent)
    throw Error("정수 분수(18/30) 또는 소수 둘째 자리까지의 백분율(60.0%)을 입력하세요.");
  const indexes = mapping.map(k => keys.indexOf(k));
  const ids = new Set(), units = new Map();
  rows.forEach((row, i) => {
    const [id, middle, result] = indexes.map(col => row[col]);
    const location = "자료 레코드 " + (i+1) + " · ";
    if (!id) throw Error(location + mapping[0] + " 식별자를 입력하세요.");
    if (ids.has(id)) throw Error(location + mapping[0] + " 식별자가 앞선 레코드와 중복됩니다.");
    ids.add(id);
    if (research && !middle) throw Error(location + mapping[1] + " 참여자 ID를 입력하세요.");
    if (!research && !["0","1"].includes(middle)) throw Error(location + mapping[1] + " 열에 0 또는 1을 입력하세요.");
    if (!["0","1"].includes(result)) throw Error(location + mapping[2] + " 열에 0 또는 1을 입력하세요.");
    if (metric === "eligible" && middle !== "1") return;
    const key = metric === "people" ? middle : id;
    const witness = {unit_id:key, record_id:id, record:i+1, positive:result === "1"};
    if (!units.has(key) || (!units.get(key).positive && witness.positive)) units.set(key, witness);
  });
  if (!units.size) return {status:"insufficient", message:"대상 집단이 0건이므로 비율을 산출할 수 없습니다."};
  if (match && (BigInt(match[2]) === 0n || BigInt(match[1]) > BigInt(match[2])))
    throw Error("분모에 양수를 입력하고 분자가 분모 이하인지 확인하세요.");
  if (percent && (BigInt(percent[1]) > 100n || (BigInt(percent[1]) === 100n && Number(percent[2] || 0) > 0)))
    throw Error("백분율은 0%에서 100% 사이로 입력하세요.");
  const yes = [...units.values()].filter(r => r.positive);
  const no = [...units.values()].find(r => !r.positive);
  let ok;
  if (percent) {
    const decimals = percent[2] || "";
    const scale = 100n * 10n ** BigInt(decimals.length);
    const denominator = BigInt(units.size);
    const rounded = (2n * BigInt(yes.length) * scale + denominator) / (2n * denominator);
    ok = rounded === BigInt(percent[1] + decimals);
  } else {
    ok = BigInt(match[1]) === BigInt(yes.length) && BigInt(match[2]) === BigInt(units.size);
  }
  return {status:ok ? "supported" : "correction", numerator:yes.length, denominator:units.size,
          examples:{numerator:yes[0] || null, denominator_only:no || null}};
}

function decodeCSV(bytes) {
  try { return new TextDecoder("utf-8", {fatal:true}).decode(bytes); }
  catch { throw Error("CSV를 UTF-8 형식으로 저장한 뒤 다시 여세요."); }
}

function previewSettings(source, keys) {
  let saved;
  try { saved = JSON.parse(source); }
  catch { throw Error("설정 JSON 형식을 확인하세요. / Check settings JSON."); }
  const fields = ["version", "metric", "columns", "headerSignature"];
  if (!saved || Array.isArray(saved) || typeof saved !== "object" ||
      Object.keys(saved).length !== fields.length || fields.some(key => !Object.hasOwn(saved, key)) || saved.version !== 1)
    throw Error("지원하는 설정 버전과 항목만 가져올 수 있습니다. / Unsupported settings format.");
  if (!["people", "visits", "eligible", "applications"].includes(saved.metric))
    throw Error("집계 기준을 먼저 선택하세요. / Select a supported metric.");
  if (!Array.isArray(keys) || !keys.length || keys.some(key => typeof key !== "string" || !key) || new Set(keys).size !== keys.length ||
      !Array.isArray(saved.headerSignature) || saved.headerSignature.length !== keys.length || saved.headerSignature.some((key, i) => key !== keys[i]))
    throw Error("원자료의 열 이름과 순서가 다릅니다. / Source headers differ in name or order.");
  if (!Array.isArray(saved.columns) || saved.columns.length !== 3 || new Set(saved.columns).size !== 3 || saved.columns.some(key => !keys.includes(key)))
    throw Error("서로 다른 원자료 열 세 개를 지정하세요. / Select three distinct source columns.");
  return {metric:saved.metric, columns:[...saved.columns]};
}

function exportSettings(keys, metric, columns) {
  const source = JSON.stringify({version:1, metric, columns, headerSignature:keys}, null, 2);
  previewSettings(source, keys);
  return source;
}

function importSettings(source, keys, confirmedMetric) {
  const saved = previewSettings(source, keys);
  if (confirmedMetric !== saved.metric)
    throw Error("이 CSV의 대상 집단과 집계 방법을 확인하세요. / Confirm this CSV's cohort and method.");
  return saved;
}

function demoCSV(type) {
  const output = [headers[type].join(",")];
  if (type === "research") {
    for (let i=1;i<=46;i++) {
      const person = i <= 30 ? i : i-30;
      output.push(["v"+i,"p"+person,Number(i<=18 || (i>30 && i<=36))].join(","));
    }
  } else {
    for (let i=1;i<=120;i++) output.push(["a"+i,Number(i<=83),Number(i<=74)].join(","));
  }
  return output.join("\n");
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {audit, parseCSV, demoCSV, decodeCSV, exportSettings, previewSettings, importSettings};
  if (require.main === module) {
    try {
      const [file,metric,claim,...cols] = process.argv.slice(2);
      if (!file || !metric || !claim) throw Error("Usage: node check.js FILE METRIC CLAIM [id unit_or_eligible outcome]. CLAIM: 18/30 or 60.0%");
      const result = audit(decodeCSV(require("node:fs").readFileSync(file)), metric, claim, cols.length ? cols : undefined);
      console.log(JSON.stringify(result));
      process.exitCode = {supported:0, correction:1, insufficient:2}[result.status];
    } catch (err) { console.log(JSON.stringify({status:"invalid",message:err.message})); process.exitCode = 2; }
  }
}
