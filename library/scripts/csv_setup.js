/* Offline CSV connection. Python report_mapping remains the authoritative validator. */
(() => {
  'use strict';
  const el = id => document.getElementById('csv-' + id);
  if (!el('file')) return;
  let mappingVersion = 0;
  let rows = [], header = [], saved = null, approved = null, loaded = false, loadVersion = 0;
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
  const sample = document.createElement('pre'); sample.id='csv-column-preview';
  el('controls').prepend(sample);
  const copy = document.createElement('button'); copy.type='button';copy.id='csv-copy';
  copy.textContent='명령 복사 / Copy command';copy.disabled=true;el('command').after(copy);
  copy.onclick=async()=>{try{await navigator.clipboard.writeText(el('command').textContent);copy.textContent='복사됨 / Copied';}catch{copy.textContent='위 명령을 선택해 복사하세요 / Select and copy the command above';}};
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
      else { if (closed || c === '"') throw Error('잘못된 CSV 따옴표 / Invalid CSV quoting'); field += c; }
    }
    if (quoted) throw Error('닫히지 않은 따옴표 / Unclosed CSV quote');
    if (field !== '' || row.length || closed) { row.push(field); result.push(row); }
    return result;
  }
  const values = name => unique(rows.map(row => row[header.indexOf(name)]));
  function reset() {
    approved = null; el('confirm').checked = false; el('download').disabled = true;
    el('command').textContent = ''; el('result').textContent = '';
    copy.disabled=true;copy.textContent='명령 복사 / Copy command';
  }
  function choices(select, names, chosen, optional = false) {
    select.replaceChildren(); select.add(new Option(optional ? '전체 / All rows' : '열 선택 / Choose column', ''));
    names.forEach(name => select.add(new Option(name, name)));
    select.value = names.includes(chosen) ? chosen : '';
  }
  function renderGroups() {
    el('groups').replaceChildren();
    if (!el('group').value) return;
    const extras = el('extra-groups').value.split(/\r?\n/).filter(name => name.trim());
    const names = unique([...values(el('group').value), ...Object.keys(saved?.regions || {}), ...extras]);
    names.forEach(name => {
      const label = document.createElement('label'), input = document.createElement('input');
      input.type = 'checkbox'; input.dataset.group = name;
      input.checked = saved ? Object.hasOwn(saved.regions, name) : true;
      input.onchange = reset; label.append(input, document.createTextNode(display(name))); el('groups').append(label);
    });
  }
  function renderStatuses() {
    el('statuses').replaceChildren();
    if (!el('status').value) return;
    values(el('status').value).forEach(name => {
      const label = document.createElement('label'), select = document.createElement('select');
      label.append(document.createTextNode(display(name))); select.dataset.status = name;
      [['choose', '選択 / 선택 / Choose'], ['pass', '정상 / Pass'], ['fail', '오류 / Fail'], ['', '미정 / Missing']].forEach(([value, title]) => select.add(new Option(title, value)));
      select.value = saved && Object.hasOwn(saved.statuses, name) ? saved.statuses[name] : 'choose';
      select.onchange = reset; label.append(select); el('statuses').append(label);
    });
  }
  function configure() {
    reset();
    const candidates=columnCandidates();
    ['id', 'group', 'status'].forEach(key => choices(el(key), header, saved ? saved.columns[key === 'group' ? 'region' : key] : candidates[key]));
    sample.textContent='열 이름 후보는 제안입니다. 판정 뜻·범위를 확인하세요. / Header candidates only; confirm outcome meanings and scope.\n'+
      header.map(name=>name+': '+values(name).slice(0,3).map(display).join(', ')).join('\n');
    choices(el('filter'), header, Object.keys(saved?.where || {})[0], true);
    el('values').value = Object.values(saved?.where || {})[0]?.join('\n') || '';
    el('extra-groups').value = '';
    renderGroups(); renderStatuses(); el('controls').hidden = false;
    ['id','group','status','filter','values','extra-groups'].forEach(key => { el(key).disabled = Boolean(saved); });
    document.querySelectorAll('#csv-groups input,#csv-statuses select').forEach(input => { input.disabled = Boolean(saved); });
    if (saved) el('result').textContent = JSON.stringify({read_only_saved_mapping:true, columns:saved.columns, groups:Object.keys(saved.regions), statuses:saved.statuses, all_scope_filters:saved.where || {}}, null, 2);
  }
  async function load() {
    const version = ++loadVersion;
    loaded = false; reset(); sample.textContent='';el('preview').disabled = true;
    try {
      if (!el('file').files.length) { el('controls').hidden = true; return; }
      const bytes = await el('file').files[0].arrayBuffer();
      if (version !== loadVersion) return;
      let text = new TextDecoder(el('encoding').value === 'cp949' ? 'euc-kr' : 'utf-8', {fatal:true, ignoreBOM:true}).decode(bytes);
      if (el('encoding').value === 'utf-8-sig') text = text.replace(/^\uFEFF/, '');
      const parsed = parse(text, el('delimiter').value === 'tab' ? '\t' : el('delimiter').value);
      header = parsed.shift() || []; rows = parsed;
      if (!header.length || unique(header).length !== header.length || header.some(name => !name.trim()) || rows.some(row => row.length !== header.length)) throw Error('열 이름 또는 행 너비 오류 / Invalid headers or row width');
      if (saved && [...Object.values(saved.columns), ...Object.keys(saved.where || {})].some(name => !header.includes(name))) throw Error('저장한 매핑의 열이 없습니다 / Saved mapping header missing');
      configure(); loaded = true;
    } catch (error) { if (version === loadVersion) { reset(); el('controls').hidden = false; el('result').textContent = error.message; } }
    finally { if (version === loadVersion) el('preview').disabled = false; }
  }
  function mapping() {
    // Reuse exactly the saved meaning/scope. Never infer exclusions for new groups.
    if (saved) return JSON.parse(JSON.stringify(saved));
    const columns = {id:el('id').value, region:el('group').value, status:el('status').value};
    if (Object.values(columns).some(name => !header.includes(name)) || unique(Object.values(columns)).length !== 3) throw Error('서로 다른 세 열을 지정하세요 / Choose three distinct columns');
    const regions = Object.create(null), statuses = Object.create(null);
    [...el('groups').querySelectorAll('input:checked')].forEach((input, i) => { const name = input.dataset.group; regions[name] = saved?.regions[name] || {ko:name, en:name, code:'r' + (i + 1)}; });
    if (!Object.keys(regions).length) throw Error('보고 집단을 선택하세요 / Select reported groups');
    [...el('statuses').querySelectorAll('select')].forEach(select => { if (select.value !== 'choose') statuses[select.dataset.status] = select.value; });
    const where = Object.create(null); const filter = el('filter').value;
    if (filter) { const allowed = el('values').value.split(/\r?\n/); if (!allowed.length) throw Error('범위 값을 지정하세요 / Supply scope values'); where[filter] = allowed; }
    const unchecked = [...el('groups').querySelectorAll('input')].some(input => !input.checked);
    if (unchecked && !where[columns.region]) where[columns.region] = Object.keys(regions);
    const result = {columns, regions, statuses, encoding:el('encoding').value, delimiter:el('delimiter').value === 'tab' ? '\t' : el('delimiter').value};
    if (Object.keys(where).length) result.where = where;
    return result;
  }
  function commands() {
    if (!approved) return;
    const source = el('source-path').value, path = el('mapping-path').value, report = el('report-path').value;
    const valid=source && path && report && ![source,path,report].some(p=>/[\r\n\0]/.test(p));
    copy.disabled=!valid;
    el('command').textContent = valid ?
      'python -X utf8 -B scripts/report_check.py table ' + quote(source) + ' ' + quote(report) + ' --mapping ' + quote(path) + ' --lang ' + document.getElementById('language').value + ' --format summary' :
      '실제 CSV·매핑·보고서 경로를 입력하세요 / Enter actual CSV, mapping and report paths.';
  }
  function preview() {
    try {
      if (!loaded) throw Error('CSV 파일을 올바르게 읽어야 합니다 / Load a valid CSV first');
      if (!el('confirm').checked) throw Error('열 의미와 범위를 확인하세요 / Confirm meaning and scope');
      const m = mapping(), seen = new Map(); let selected = 0, excluded = 0, pass = 0, fail = 0, missing = 0;
      rows.forEach((row, index) => {
        if (Object.entries(m.where || {}).some(([column, allowed]) => !allowed.includes(row[header.indexOf(column)]))) { excluded++; return; }
        const [id, group, status] = ['id', 'region', 'status'].map(key => row[header.indexOf(m.columns[key])]);
        if (!id.trim() || !Object.hasOwn(m.regions, group) || !Object.hasOwn(m.statuses, status)) throw Error('행 / Row ' + (index + 2) + ': ID·집단·판정을 확인하세요 / Missing ID or unmapped group/outcome');
        const value = JSON.stringify([group,status]);
        if (seen.has(id) && seen.get(id) !== value) throw Error('충돌 ID / Conflicting ID at row ' + (index + 2));
        selected++; if (seen.has(id)) return; seen.set(id, value);
        if (m.statuses[status] === 'pass') pass++; else if (m.statuses[status] === 'fail') fail++; else missing++;
      });
      approved = m; el('download').disabled = false;
      el('result').textContent = JSON.stringify({input_rows:rows.length, selected_rows:selected, excluded_rows:excluded, unique_ids:seen.size, pass, fail, missing, valid_denominator:pass+fail, failed_rate:pass+fail ? fail/(pass+fail) : null, all_scope_filters:m.where || {}}, null, 2);
      commands();
    } catch (error) { approved = null; el('download').disabled = true; el('command').textContent = ''; el('result').textContent = error.message; }
  }
  el('file').onchange = () => {
    el('source-path').value = el('file').files[0]?.name || '';
    el('report-path').value = '';
    if (!el('mapping').files.length || saved) load();
  };
  el('encoding').onchange = () => { reset(); load(); }; el('delimiter').onchange = () => { reset(); load(); };
  document.getElementById('language').addEventListener('change',commands);
  el('group').onchange = () => { reset(); renderGroups(); }; el('status').onchange = () => { reset(); renderStatuses(); };
  el('extra-groups').onchange = () => { reset(); renderGroups(); };
  ['id','filter','values'].forEach(name => el(name).onchange = reset);
  ['source-path','mapping-path','report-path'].forEach(name => el(name).oninput = commands);
  el('confirm').onchange = () => { approved = null; el('download').disabled = true; el('command').textContent = '';copy.disabled=true; };
  el('preview').onclick = preview;
  el('new').onclick = () => {
    mappingVersion++;
    saved = null; el('mapping').value = ''; el('mapping-path').value = 'mapping.json';
    el('encoding').disabled = el('delimiter').disabled = false;
    load();
  };
  el('mapping').onchange = async () => {
    const version = ++mappingVersion;
    ++loadVersion;
    loaded = false; saved = null; reset();
    el('encoding').disabled = el('delimiter').disabled = true;
    const file = el('mapping').files[0];
    if (!file) return el('new').click();
    el('mapping-path').value = file.name;
    el('controls').hidden = false;
    el('preview').disabled = true;
    try {
      const text = await file.text();
      if (version !== mappingVersion) return;
      saved = JSON.parse(text);
      if (!saved || typeof saved !== 'object' || Array.isArray(saved) || Object.keys(saved).some(key => !['columns','regions','statuses','where','encoding','delimiter'].includes(key))) throw Error('매핑 형식 오류 / Invalid mapping structure');
      const object = value => value && typeof value === 'object' && !Array.isArray(value);
      if (!object(saved.columns) || Object.keys(saved.columns).sort().join(',') !== 'id,region,status' || Object.values(saved.columns).some(value => typeof value !== 'string' || !value.trim()) || unique(Object.values(saved.columns)).length !== 3 ||
          !object(saved.regions) || !Object.keys(saved.regions).length || Object.values(saved.regions).some(value => !object(value) || ['ko','en'].some(key => typeof value[key] !== 'string' || !value[key].trim())) ||
          !object(saved.statuses) || !Object.keys(saved.statuses).length || Object.values(saved.statuses).some(value => !['pass','fail',''].includes(value)) ||
          (saved.where !== undefined && (!object(saved.where) || Object.entries(saved.where).some(([key, values]) => !key.trim() || !Array.isArray(values) || !values.length || values.some(value => typeof value !== 'string'))))) throw Error('매핑 열·집단·판정 형식 오류 / Invalid mapped columns, groups or outcomes');
      const encoding = saved.encoding ?? 'utf-8-sig', delimiter = saved.delimiter ?? ',';
      if (!['utf-8-sig','utf-8','cp949'].includes(encoding) || ![',',';','\t'].includes(delimiter))
        throw Error('지원하지 않는 설정 / Unsupported settings');
      el('encoding').value = encoding;
      el('delimiter').value = delimiter === '\t' ? 'tab' : delimiter;
      await load();
    } catch (error) {
      if (version !== mappingVersion) return;
      saved = null; loaded = false; reset();
      el('result').textContent = error.message + ' · 새 연결 설정 / Choose New connection';
    }
  };
  el('download').onclick = () => {
    if (!approved) return;
    const url = URL.createObjectURL(new Blob([JSON.stringify(approved, null, 2) + '\n'], {type:'application/json'}));
    const link = document.createElement('a'); link.href = url; link.download = 'mapping.json'; link.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
  };
})();
