/* Offline CSV connection. Python report_mapping remains the authoritative validator. */
(() => {
  'use strict';
  const el = id => document.getElementById('csv-' + id);
  if (!el('file')) return;
  const language = document.getElementById('language');
  const words = (ko, en) => language.value === 'en' ? en : ko;
  const serialized = mapping => JSON.stringify(mapping, null, 2) + '\n';
  async function digest(bytes) {
    if (!globalThis.crypto?.subtle) throw Error(words('파일 일치 확인을 사용할 수 없습니다. 최신 브라우저에서 START.html을 여세요.',
      'File verification is unavailable. Open START.html in a current browser.'));
    const hash = await crypto.subtle.digest('SHA-256', bytes);
    return Array.from(new Uint8Array(hash), byte => byte.toString(16).padStart(2,'0')).join('');
  }
  let sourceHash, savedHash, previewVersion = 0, mappingVersion = 0;
  let rows = [], header = [], saved = null, approved = null, loadVersion = 0;
  const display = value => value === '' ? '(빈 값 / blank)' : value;
  const unique = values => [...new Set(values)];
  const aliases = {id:['id','case','case_id','record_id','사례id','점검id'],
    group:['group','team','region','집단','부서','지역'], status:['status','outcome','result','판정','결과']};
  function columnCandidates() {
    const found = Object.fromEntries(Object.entries(aliases).map(([role,names]) => {
      const matches = header.filter(name => names.includes(name.trim().toLowerCase()));
      return [role, matches.length === 1 ? matches[0] : ''];
    }));
    return new Set(Object.values(found).filter(Boolean)).size === Object.values(found).filter(Boolean).length ? found : {};
  }
  const copy = document.createElement('button'); copy.type='button';copy.id='csv-copy';
  copy.textContent=words('명령 복사','Copy command');copy.disabled=true;el('command').after(copy);
  copy.onclick=async()=>{try{await navigator.clipboard.writeText(el('command').textContent);copy.textContent=words('복사됨','Copied');}catch{copy.textContent=words('위 명령을 선택해 복사하세요','Select and copy the command above');}};
  const quote = value => "'" + value.replaceAll("'", "''") + "'";
  function parse(text, delimiter) {
    const result = []; let row = [], field = '', quoted = false, closed = false;
    for (let i = 0; i < text.length; i++) {
      const c = text[i];
      if (quoted) {
        if (c === '"' && text[i + 1] === '"') { field += '"'; i++; }
        else if (c === '"') { quoted = false; closed = true; }
        else field += c;
      } else if (c === delimiter || c === '\n' || c === '\r') {
        row.push(field); field = ''; closed = false;
        if (c !== delimiter) { result.push(row); row = []; if (c === '\r' && text[i + 1] === '\n') i++; }
      } else if (c === '"' && field === '' && !closed) quoted = true;
      else { if (closed || c === '"') throw Error(words('잘못된 CSV 따옴표', 'Invalid CSV quoting')); field += c; }
    }
    if (quoted) throw Error(words('닫히지 않은 따옴표', 'Unclosed CSV quote'));
    if (field !== '' || row.length || closed) { row.push(field); result.push(row); }
    return result;
  }
  function values(name) {
    const index = header.indexOf(name);
    return unique(rows.map(row => row[index]));
  }
  function reset() {
    previewVersion++;
    approved = null; el('confirm').checked = false; el('download').disabled = true;
    el('command').textContent = ''; el('result').textContent = '';
    copy.disabled=true;copy.textContent=words('명령 복사','Copy command');
  }
  function clearConnection(message = '') {
    reset();
    rows = []; header = [];
    el('controls').hidden = true;
    el('error').textContent = message;
    for (const key of ['id','group','status','filter','groups','statuses']) el(key).replaceChildren();
    el('values').value = el('extra-groups').value = '';
    el('report-path').value = '';
  }
  function choices(select, names, chosen, optional = false) {
    select.replaceChildren(); select.add(new Option(optional ? '전체 / All rows' : '열 선택 / Choose column', ''));
    names.forEach(name => select.add(new Option(name, name)));
    select.value = names.includes(chosen) ? chosen : '';
  }
  function renderGroups(keepSelection = false) {
    const excluded = new Set(keepSelection ? [...el('groups').querySelectorAll('input')].filter(item => !item.checked).map(item => item.dataset.group) : []);
    el('groups').replaceChildren();
    if (!el('group').value) return;
    const extras = el('extra-groups').value.split(/\r?\n/).filter(name => name.trim());
    const names = unique([...values(el('group').value), ...Object.keys(saved?.regions || {}), ...extras]);
    names.forEach(name => {
      const label = document.createElement('label'), input = document.createElement('input');
      input.type = 'checkbox'; input.dataset.group = name;
      input.checked = saved ? Object.hasOwn(saved.regions, name) : !excluded.has(name);
      input.onchange = reset; label.append(input, document.createTextNode(display(name))); el('groups').append(label);
    });
  }
  function renderStatuses() {
    el('statuses').replaceChildren();
    if (!el('status').value) return;
    values(el('status').value).forEach(name => {
      const label = document.createElement('label'), select = document.createElement('select');
      label.append(document.createTextNode(display(name))); select.dataset.status = name;
      [['choose', '선택 / Choose'], ['pass', '정상 / Pass'], ['fail', '오류 / Fail'], ['', '미정 / Missing']].forEach(([value, title]) => select.add(new Option(title, value)));
      select.value = saved && Object.hasOwn(saved.statuses, name) ? saved.statuses[name] : 'choose';
      select.onchange = reset; label.append(select); el('statuses').append(label);
    });
  }
  function scopeText(mapping) {
    const filters = Object.entries(mapping.where || {}).map(([column, values]) =>
      column + ' ∈ ' + JSON.stringify(values));
    return words('포함 범위 ', 'Included scope ') + (filters.join(' & ') || words('전체', 'All rows'));
  }
  function configure() {
    const candidates = saved ? null : columnCandidates();
    ['id', 'group', 'status'].forEach(key => choices(el(key), header, saved ? saved.columns[key === 'group' ? 'region' : key] : candidates[key]));
    choices(el('filter'), header, Object.keys(saved?.where || {})[0], true);
    el('values').value = Object.values(saved?.where || {})[0]?.join('\n') || '';
    renderGroups(); renderStatuses(); el('controls').hidden = false;
    ['id','group','status','filter','extra-groups'].forEach(key => { el(key).disabled = Boolean(saved); });
    el('values').disabled = Boolean(saved) || !el('filter').value;
    document.querySelectorAll('#csv-groups input,#csv-statuses select').forEach(input => { input.disabled = Boolean(saved); });
    if (saved) {
      el('result').textContent = words('저장한 매핑 · ', 'Saved mapping · ') + scopeText(saved);
    }
  }
  async function load() {
    const version = ++loadVersion;
    clearConnection();
    try {
      if (!el('file').files.length) return;
      const bytes = await el('file').files[0].arrayBuffer();
      const hash = await digest(bytes);
      if (version !== loadVersion) return;
      sourceHash = hash;
      let text = new TextDecoder(el('encoding').value === 'cp949' ? 'euc-kr' : 'utf-8', {fatal:true, ignoreBOM:true}).decode(bytes);
      if (el('encoding').value === 'utf-8-sig') text = text.replace(/^\uFEFF/, '');
      const parsed = parse(text, el('delimiter').value === 'tab' ? '\t' : el('delimiter').value);
      header = parsed.shift() || []; rows = parsed;
      if (!header.length || unique(header).length !== header.length || header.some(name => !name.trim()) || rows.some(row => row.length !== header.length)) throw Error(words('열 이름 또는 행 너비 오류', 'Invalid headers or row width'));
      if (saved && [...Object.values(saved.columns), ...Object.keys(saved.where || {})].some(name => !header.includes(name))) throw Error(words('저장한 매핑의 열이 없습니다', 'Saved mapping header missing'));
      configure();
    } catch (error) {
      if (version !== loadVersion) return;
      clearConnection(error.message + ' ' + words('원장·인코딩·구분자를 확인한 뒤 다시 선택하세요.',
        'Check the records, encoding and delimiter, then select the file again.'));
      el('file').value = ''; // Allow reselecting a corrected file under the same name.
      el('file').focus();
    }
  }
  function mapping() {
    // Reuse exactly the saved meaning/scope. Never infer exclusions for new groups.
    if (saved) return saved;
    const columns = {id:el('id').value, region:el('group').value, status:el('status').value};
    if (Object.values(columns).some(name => !header.includes(name)) || unique(Object.values(columns)).length !== 3) throw Error(words('서로 다른 세 열을 지정하세요', 'Choose three distinct columns'));
    const regions = Object.create(null), statuses = Object.create(null);
    [...el('groups').querySelectorAll('input:checked')].forEach((input, i) => { const name = input.dataset.group; regions[name] = {ko:name, en:name, code:'r' + (i + 1)}; });
    if (!Object.keys(regions).length) throw Error(words('보고 집단을 선택하세요', 'Select reported groups'));
    [...el('statuses').querySelectorAll('select')].forEach(select => { if (select.value !== 'choose') statuses[select.dataset.status] = select.value; });
    const where = Object.create(null); const filter = el('filter').value;
    if (filter) {
      const allowed = el('values').value.split(/\r?\n/).filter(value => value.trim());
      if (!allowed.length) throw Error(words('포함할 값을 입력하세요', 'Supply nonblank scope values'));
      where[filter] = allowed;
    }
    const unchecked = [...el('groups').querySelectorAll('input')].some(input => !input.checked);
    if (unchecked) {
      const group = columns.region;
      where[group] = where[group]?.filter(name => Object.hasOwn(regions, name)) ?? Object.keys(regions);
      if (!where[group].length) throw Error(words(
        '집단 필터와 선택한 보고 집단이 겹치지 않습니다. 포함 값을 확인하세요.',
        'The group filter matches none of the selected report groups. Review the included values.'));
    }
    const result = {columns, regions, statuses, encoding:el('encoding').value, delimiter:el('delimiter').value === 'tab' ? '\t' : el('delimiter').value};
    if (Object.keys(where).length) result.where = where;
    return result;
  }
  function commands() {
    if (!approved) return;
    const source = el('source-path').value, path = el('mapping-path').value, report = el('report-path').value;
    const valid = [source,path,report].every(p => p.trim() && !/[\r\n\0\u2018-\u201b]/.test(p));
    copy.disabled = !valid;
    copy.textContent = words('명령 복사','Copy command');
    const format = el('status-only').checked ? 'status' : 'summary';
    el('command').textContent = valid ?
      'python -X utf8 -B scripts/report_check.py table ' + quote(source) + ' ' + quote(report) + ' --mapping ' + quote(path) +
      ' --preview-sha256 ' + sourceHash + ' ' + approved.hash + ' --lang ' + language.value + ' --format ' + format :
      words('CSV·매핑·보고서 경로를 입력하세요. 줄바꿈과 곡선형 작은따옴표는 제외하세요.', 'Enter all three paths without line breaks or curly apostrophes.');
  }
  async function preview() {
    const version = ++previewVersion;
    try {
      if (el('controls').hidden) return;
      if (!el('confirm').checked) throw Error(words('열 의미와 범위를 확인하세요', 'Confirm meaning and scope'));
      const m = mapping(), seen = new Map(); let selected = 0, excluded = 0, pass = 0, fail = 0, missing = 0;
      const [idIndex, groupIndex, statusIndex] = ['id', 'region', 'status'].map(key => header.indexOf(m.columns[key]));
      const filters = Object.entries(m.where || {}).map(([column, allowed]) => [header.indexOf(column), new Set(allowed)]);
      rows.forEach((row, index) => {
        if (filters.some(([position, allowed]) => !allowed.has(row[position]))) { excluded++; return; }
        const id = row[idIndex], group = row[groupIndex], status = row[statusIndex];
        if (!id.trim() || !Object.hasOwn(m.regions, group) || !Object.hasOwn(m.statuses, status))
          throw Error(words(`${index + 2}번째 레코드의 ID·집단·판정을 확인하세요.`,
            `Check the ID, group and outcome at record ${index + 2}.`));
        const value = JSON.stringify([group,status]);
        if (seen.has(id) && seen.get(id) !== value)
          throw Error(words(`${index + 2}번째 레코드의 ID가 충돌합니다. 원장의 집단·판정을 확인하세요.`,
            `Conflicting ID at record ${index + 2}. Check the group and outcome in the records.`));
        selected++; if (seen.has(id)) return; seen.set(id, value);
        if (m.statuses[status] === 'pass') pass++; else if (m.statuses[status] === 'fail') fail++; else missing++;
      });
      if (rows.length && !selected) throw Error(words(
        '모든 행이 제외됐습니다. 대상과 필터를 확인하세요. 저장한 매핑은 새 연결에서 수정하세요.',
        'All rows were excluded. Review your filters. Choose New connection to change a saved mapping.'));
      validateRegions(m.regions);
      if (!Object.keys(m.statuses).length) throw Error(words(
        '판정 규칙이 없습니다. 기존 매핑을 열거나 판정 값이 있는 원장을 선택하세요.',
        'No outcome rules. Load a saved mapping or choose records with outcomes.'));
      const hash = saved ? savedHash : await digest(new TextEncoder().encode(serialized(m)));
      if (version !== previewVersion) return;
      approved = {mapping:m, hash}; el('download').disabled = Boolean(saved);
      const valid = pass + fail;
      const counts = words(
        `입력 ${rows.length}행 · 선택 ${selected} · 제외 ${excluded} · 고유 ID ${seen.size} · 미정 ${missing} · 유효 분모 ${valid}`,
        `Input ${rows.length} rows · Selected ${selected} · Excluded ${excluded} · Distinct IDs ${seen.size} · Pending ${missing} · Valid denominator ${valid}`);
      const rate = !rows.length ? words('헤더만 있습니다. 이번 회차가 0건인지 확인하세요.', 'Header only. Confirm this batch has no records.') :
        valid ? words(`부적합 ${fail}/${valid}`, `Failed ${fail}/${valid}`) :
        words('유효 판정 없음 · 비율 미산출', 'No valid outcomes · Rate unavailable');
      el('result').textContent = scopeText(m) + '\n' + counts + '\n' + rate + '\n' +
        words('연결 미리보기입니다. 보고서 사본은 아래 명령으로 검산하세요.', 'Connection preview. Run the command below to check the report copy.');
      commands();
    } catch (error) {
      if (version !== previewVersion) return;
      reset(); el('result').textContent = error.message;
      el(saved ? 'new' : 'confirm').focus();
    }
  }
  el('file').onchange = () => {
    el('source-path').value = el('file').files[0]?.name || '';
    if (!el('mapping').files.length) el('mapping-path').value = 'mapping.json';
    if (!el('encoding').disabled || saved) load();
  };
  el('encoding').onchange = el('delimiter').onchange = load;
  language.addEventListener('change',reset);
  el('group').onchange = () => { reset(); renderGroups(); }; el('status').onchange = () => { reset(); renderStatuses(); };
  el('extra-groups').oninput = () => { reset(); renderGroups(true); };
  el('id').onchange = el('values').oninput = reset;
  el('filter').onchange = () => {
    reset();
    el('values').value = '';
    el('values').disabled = !el('filter').value;
  };
  ['source-path','mapping-path','report-path'].forEach(name => el(name).oninput = commands);
  el('status-only').onchange = commands;
  el('confirm').onchange = () => { if (!el('confirm').checked) reset(); };
  el('preview').onclick = preview;
  el('new').onclick = () => {
    mappingVersion++;
    saved = null; el('mapping').value = ''; el('mapping-path').value = 'mapping.json';
    el('encoding').disabled = el('delimiter').disabled = false;
    load();
  };
  function validateRegions(regions) {
    const codes = new Set(), labels = new Set();
    for (const [i, names] of Object.values(regions).entries()) {
      const code = Object.hasOwn(names, 'code') ? names.code : 'r' + (i + 1);
      const label = names[language.value].normalize('NFKC').trim().replace(/\s+/g,' ').toLowerCase();
      if (typeof code !== 'string' || !code || code.trim() !== code || codes.has(code) || labels.has(label) ||
          Object.keys(names).some(key => !['code','ko','en'].includes(key)))
        throw Error(words('집단 코드와 표시 이름을 확인한 뒤 매핑을 다시 여세요.',
          'Check group codes and display names, then reopen the mapping.'));
      codes.add(code); labels.add(label);
    }
  }
  function readMapping(text) {
    const mapping = JSON.parse(text);
    // JSON.parse accepts repeated keys. Inspect keys in each already-valid object before reuse.
    const objects = [];
    for (const match of text.matchAll(/"(?:\\.|[^"\\])*"(\s*:)?|[{}]/g)) {
      if (match[0] === '{') objects.push(new Set());
      else if (match[0] === '}') objects.pop();
      else if (match[1]) {
        const key = JSON.parse(match[0].slice(0, -match[1].length));
        const keys = objects[objects.length - 1];
        if (keys.has(key)) throw Error(words('매핑에 중복 키가 있습니다. 수정한 파일을 다시 여세요.',
          'Duplicate mapping key. Correct the file and reopen it.'));
        keys.add(key);
      }
    }
    return mapping;
  }
  el('mapping').onchange = async () => {
    const version = ++mappingVersion;
    ++loadVersion;
    saved = null; clearConnection();
    el('encoding').disabled = el('delimiter').disabled = true;
    const file = el('mapping').files[0];
    if (!file) return el('new').click();
    el('mapping-path').value = file.name;
    try {
      const bytes = await file.arrayBuffer();
      const hash = await digest(bytes);
      if (version !== mappingVersion) return;
      const text = new TextDecoder('utf-8', {fatal:true}).decode(bytes);
      saved = readMapping(text);
      savedHash = hash;
      if (!saved || typeof saved !== 'object' || Array.isArray(saved) || Object.keys(saved).some(key => !['columns','regions','statuses','where','encoding','delimiter'].includes(key))) throw Error(words('매핑 형식 오류', 'Invalid mapping structure'));
      const object = value => value && typeof value === 'object' && !Array.isArray(value);
      if (!object(saved.columns) || Object.keys(saved.columns).sort().join(',') !== 'id,region,status' || Object.values(saved.columns).some(value => typeof value !== 'string' || !value.trim()) || unique(Object.values(saved.columns)).length !== 3 ||
          !object(saved.regions) || !Object.keys(saved.regions).length || Object.values(saved.regions).some(value => !object(value) || ['ko','en'].some(key => typeof value[key] !== 'string' || !value[key].trim())) ||
          !object(saved.statuses) || !Object.keys(saved.statuses).length || Object.values(saved.statuses).some(value => !['pass','fail',''].includes(value)) ||
          (saved.where !== undefined && (!object(saved.where) || Object.entries(saved.where).some(([key, values]) => !key.trim() || !Array.isArray(values) || !values.length || values.some(value => typeof value !== 'string'))))) throw Error(words('매핑 열·집단·판정 형식 오류', 'Invalid mapped columns, groups or outcomes'));
      const encoding = Object.hasOwn(saved, 'encoding') ? saved.encoding : 'utf-8-sig';
      const delimiter = Object.hasOwn(saved, 'delimiter') ? saved.delimiter : ',';
      if (!['utf-8-sig','utf-8','cp949'].includes(encoding) || ![',',';','\t'].includes(delimiter))
        throw Error(words('지원하지 않는 설정', 'Unsupported settings'));
      el('encoding').value = encoding;
      el('delimiter').value = delimiter === '\t' ? 'tab' : delimiter;
      await load();
    } catch (error) {
      if (version !== mappingVersion) return;
      saved = null;
      clearConnection(words('매핑을 다시 선택하거나 새 연결을 여세요.', 'Reopen the mapping or choose New connection.') +
        ' ' + (error instanceof SyntaxError ? words('JSON 형식을 확인하세요.', 'Check the JSON syntax.') : error.message));
      el('mapping').value = ''; // Browsers suppress change when the same path is selected twice.
      el('mapping').focus();
    }
  };
  el('download').onclick = () => {
    if (!approved || saved) return;
    const url = URL.createObjectURL(new Blob([serialized(approved.mapping)], {type:'application/json'}));
    const link = document.createElement('a'); link.href = url; link.download = 'mapping.json'; link.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
  };
})();
