from __future__ import annotations

from pathlib import Path

from .record_details import DETAIL_HTML, RECORD_VIEW_JS, PROJECT_LINKS_JS


HTML = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Idaho Public Project Intelligence</title>
<meta name="color-scheme" content="light dark">
<script>
try {
  const saved=localStorage.getItem('idaho-public-projects-appearance');
  if(['light','dark','system'].includes(saved)) document.documentElement.dataset.theme=saved;
} catch (_) {}
</script>
<style>
:root {
  color-scheme: light dark;
  font-family: Inter, system-ui, -apple-system, "Segoe UI", sans-serif;
  --page: light-dark(#f5f7fb, #151b27);
  --panel: light-dark(#fff, #1c2636);
  --alternate: light-dark(#f0f4f9, #243145);
  --ink: light-dark(#172033, #eef3fa);
  --muted: light-dark(#52627a, #b8c5d8);
  --line: light-dark(#d9e1ed, #42516a);
  --blue: light-dark(#164fb3, #a9ccff);
}
:root[data-theme="light"] { color-scheme: light; }
:root[data-theme="dark"] { color-scheme: dark; }
* { box-sizing: border-box; }
[hidden] { display: none !important; }
body { margin: 0; background: var(--page); color: var(--ink); }
header {
  display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap;
  gap: .375rem 1rem; padding: .625rem max(.75rem, calc((100% - 1540px) / 2));
  background: var(--panel); border-bottom: 1px solid var(--line);
}
header h1 { margin: 0; font-size: clamp(1.1rem, 3vw, 1.5rem); }
header p { margin: .125rem 0 0; color: var(--muted); font-size: .875rem; }
.appearance-control { display: flex; align-items: center; gap: .375rem; }
main { max-width: 1564px; margin: 0 auto; padding: .75rem; }
.panel { min-width: 0; padding: .75rem; margin-bottom: .625rem; border: 1px solid var(--line); border-radius: .625rem; background: var(--panel); }
.muted { color: var(--muted); }
a { color: var(--blue); text-underline-offset: .15em; overflow-wrap: anywhere; }
:focus-visible { outline: 3px solid var(--blue); outline-offset: 2px; }
input, select, button {
  min-height: 44px; min-width: 0; max-width: 100%; padding: .45rem .55rem; font: inherit;
  border: 1px solid var(--line); border-radius: .5rem; background: var(--panel); color: var(--ink);
}
button { width: auto; cursor: pointer; font-weight: 600; }
:is(button, select):not(:disabled):hover { background: var(--alternate); }
button:disabled { cursor: default; opacity: .6; }
.record-toolbar, .result-heading { display: flex; align-items: baseline; gap: .375rem .75rem; flex-wrap: wrap; }
.record-toolbar { margin-bottom: .375rem; }
.record-toolbar h2, .result-heading h2 { margin: 0; font-size: 1.125rem; }
.record-toolbar h2 { margin-right: auto; }
.filters, .date-filters { display: grid; gap: .375rem .5rem; align-items: end; }
.filters { grid-template-columns: minmax(10rem, 1.55fr) repeat(5, minmax(0, 1fr)); }
.date-filters { grid-template-columns: repeat(5, minmax(0, 1fr)); }
.filters label, .date-filters label { display: grid; min-width: 0; gap: .125rem; font-size: .875rem; }
.filters input, .filters select, .date-filters input, .date-filters select { width: 100%; }
.advanced { margin-block: .375rem; }
.advanced summary, .dashboard-secondary summary { min-height: 44px; padding: .625rem; cursor: pointer; font-weight: 650; }
.inventory-line, #active-filters, .summary-context { margin: .375rem 0; color: var(--muted); font-size: .875rem; }
.cards { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)) minmax(12rem, 1.65fr); gap: .375rem; }
.card { min-width: 0; padding: .375rem .625rem; border: 1px solid var(--line); border-radius: .5rem; background: var(--alternate); }
.label, .card p { color: var(--muted); font-size: .8rem; }
.card p { margin: 0; }
.value { font-size: 1.2rem; font-weight: 700; overflow-wrap: anywhere; }
.result-heading .result-count { font-size: .875rem; }
.mobile-sort { display: none; }
.table-wrap { overflow: auto; max-width: 100%; border: 1px solid var(--line); border-radius: .5rem; margin-top: .375rem; }
table { width: 100%; border-collapse: collapse; font-size: .875rem; }
th, td { padding: .375rem .5rem; border-bottom: 1px solid var(--line); text-align: left; vertical-align: top; }
th { white-space: nowrap; background: var(--alternate); color: var(--muted); }
th button { min-height: 44px; background: transparent; border: 0; white-space: nowrap; }
th[aria-sort="ascending"] button, th[aria-sort="descending"] button { color: var(--blue); }
tbody tr:nth-child(even) { background: var(--alternate); }
td { overflow-wrap: anywhere; }
td.score { white-space: nowrap; }
.sort-arrow { color: var(--blue); }
.badge { display: inline-block; padding: .125rem .375rem; border-radius: .5rem; background: var(--alternate); font-size: .8125rem; font-weight: 600; }
.project { min-width: 12rem; }
.project a { font-weight: 700; }
.desc { max-width: 29rem; margin-top: .125rem; color: var(--muted); }
.record-detail-link { display: flex; align-items: center; width: fit-content; min-height: 44px; }
.evidence-kind, td small { display: block; color: var(--muted); font-size: .8125rem; }
.empty { padding: .75rem; text-align: center; color: var(--muted); }
.pagination, .feeds { display: flex; flex-wrap: wrap; align-items: center; gap: .375rem .5rem; margin-top: .5rem; }
.feeds a, .download-links a { display: inline-flex; align-items: center; min-height: 44px; }
.download-links { display: flex; flex-wrap: wrap; gap: .375rem .75rem; }
.dashboard-secondary { display: grid; gap: .375rem; }
.dashboard-secondary > details { min-width: 0; border: 1px solid var(--line); border-radius: .5rem; background: var(--panel); }
.dashboard-secondary > details[open] { padding: 0 .75rem .75rem; }
.dashboard-secondary > details[open] > summary { margin-inline: -.75rem; border-bottom: 1px solid var(--line); }
.dashboard-secondary p { margin: .375rem 0; }
@media (max-width: 70rem) {
  .filters, .date-filters { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .cards { grid-template-columns: repeat(3, minmax(0, 1fr)); }
}
@media (max-width: 64rem) {
  .mobile-sort { display: flex; align-items: center; flex-wrap: wrap; gap: .375rem; margin-block: .375rem; }
  .mobile-sort select { flex: 1 1 11rem; }
  .table-wrap { overflow: visible; border: 0; }
  thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  table, tbody { display: block; }
  thead button { display: none; }
  tbody tr { display: flex; flex-direction: column; }
  tbody tr { min-width: 0; padding: .25rem .5rem; margin-bottom: .5rem; border: 1px solid var(--line); border-radius: .5rem; }
  td { display: grid; grid-template-columns: minmax(5.5rem, .5fr) minmax(0, 1fr); padding: .25rem 0; gap: .375rem; border: 0; }
  td::before { content: attr(data-label); color: var(--muted); font-weight: 650; }
  td.project { min-width: 0; order: -1; }
  td.empty { display: block; }
}
@media (max-width: 40rem) {
  .filters, .date-filters { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .filters > label[for="search"] { grid-column: 1 / -1; }
  .cards { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .card { padding: .25rem .375rem; }
  .bid-card { grid-column: 1 / -1; }
  .value { font-size: 1rem; }
  .result-heading { gap: .125rem .375rem; }
}
</style>
</head>
<body>
<header>
  <div>
    <h1>Idaho Public Project Intelligence</h1>
    <p>Published snapshot · <time id="updated">Loading…</time></p>
  </div>
  <div class="appearance-control">
    <label for="appearance">Appearance</label>
    <select id="appearance">
      <option value="light">Soft Light</option><option value="dark">Slate Dark</option><option value="system">Use System</option>
    </select>
  </div>
</header>
<main>
<section class="panel" aria-label="Find procurement records">
  <div class="record-toolbar">
    <h2>Find projects</h2>
    <button id="export-csv" type="button" aria-label="Download filtered CSV" disabled>Export CSV</button>
    <button id="reset" type="button" aria-label="Reset filters">Reset</button>
  </div>
<div class="filters">
  <label for="search">Search<input id="search" placeholder="Search any project, agency, bidder, number…"></label>
  <label for="view">Procurement view<select id="view"><option value="">All records</option><option value="open">Open opportunities</option><option value="results">Bid results / awards</option></select></label>
  <label for="source">Source<select id="source"><option value="">All sources</option></select></label>
  <label for="stage">Stage<select id="stage"><option value="">All stages</option></select></label>
  <label for="category">Category<select id="category"><option value="">All categories</option></select></label>
  <label for="type">Solicitation type<select id="type"><option value="">All solicitation types</option></select></label>
</div>
  <details class="advanced" id="advanced-filters">
    <summary>Date and score filters</summary>
<div class="date-filters">
  <label for="dateField">Date evidence<select id="dateField"><option value="due_date">Filter by due / bid date</option><option value="posted_date">Filter by posted date</option><option value="first_seen">Filter by first seen</option></select></label>
  <label for="datePreset">Date range<select id="datePreset"><option value="">All dates</option><option value="next7">Next 7 days</option><option value="next14">Next 14 days</option><option value="next30">Next 30 days</option><option value="last7">Last 7 days</option><option value="last30">Last 30 days</option><option value="last90">Last 90 days</option></select></label>
  <label for="dateFrom">From date<input id="dateFrom" type="date" aria-label="From date"></label>
  <label for="dateTo">Through date<input id="dateTo" type="date" aria-label="To date"></label>
  <label for="minScore">Minimum score<select id="minScore"><option value="0">Any score</option><option value="40">Score 40+</option><option value="60">Score 60+</option><option value="80">Score 80+</option></select></label>
</div>
  </details>

  <p class="inventory-line"><strong id="total">—</strong> published procurement records in covered sources</p>
  <div class="cards" aria-label="Matching procurement summary">
    <div class="card"><div class="label">Matching records</div><div class="value" id="matchingTotal">—</div></div>
    <div class="card"><div class="label">Open or upcoming</div><div class="value" id="openCount">—</div><p id="openBreakdown"></p></div>
    <div class="card"><div class="label">Bid results / award stage</div><div class="value" id="resultsCount">—</div><p id="resultBreakdown"></p></div>
    <div class="card"><div class="label">Closed records</div><div class="value" id="closedCount">—</div></div>
    <div class="card bid-card"><div class="label">Lowest submitted bids</div><div class="value" id="bidTotal">—</div><p id="bidCoverage"></p></div>
  </div>
  <p class="summary-context">Open or upcoming · <strong id="tvCount">—</strong> Treasure Valley · <strong id="buildingCount">—</strong> building / facility</p>
  <p id="active-filters" hidden></p>
</section>

<section class="panel" aria-labelledby="results-heading">
  <div class="result-heading">
    <h2 id="results-heading">Public project records</h2>
    <span class="result-count muted" id="count" aria-live="polite">Loading…</span>
  </div>
  <label for="mobile-sort" class="mobile-sort">Sort results
    <select id="mobile-sort" aria-label="Sort results on phone"></select>
  </label>
<nav class="pagination" aria-label="Project result pages"><button id="prev-page" type="button" disabled>Previous</button><button id="next-page" type="button" disabled>Next</button><span id="page-summary" aria-live="polite"></span><label for="page-size">Rows per page</label><select id="page-size"><option>25</option><option selected>50</option><option>100</option></select></nav>
<div class="table-wrap"><table id="project-results" role="table" aria-label="Matching procurement records">
<thead role="rowgroup"><tr role="row">
<th scope="col" role="columnheader" class="sortable" data-sort="score" aria-label="Score"><button type="button">Score<span class="sort-arrow">▼</span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="due_date" aria-label="Recorded date"><button type="button">Recorded date<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="posted_date" aria-label="Posted"><button type="button">Posted<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="agency" aria-label="Agency"><button type="button">Agency<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="title" aria-label="Project / Location"><button type="button">Project / Location<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="stage" aria-label="Stage"><button type="button">Stage<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="solicitation_type" aria-label="Type"><button type="button">Type<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="solicitation_number" aria-label="Number"><button type="button">Number<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="category" aria-label="Category"><button type="button">Category<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="estimated_value" aria-label="Reported amount"><button type="button">Reported amount<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="bidders" aria-label="Bidders"><button type="button">Bidders<span class="sort-arrow"></span></button></th>
<th scope="col" role="columnheader" class="sortable" data-sort="first_seen" aria-label="First seen"><button type="button">First seen<span class="sort-arrow"></span></button></th>
</tr></thead><tbody id="rows" role="rowgroup"></tbody>
</table></div>
</section>

<section class="dashboard-secondary" aria-label="Source information, downloads and subscriptions">
  <details id="coverage" data-secondary>
    <summary>Source coverage</summary>
    <p class="muted">The inventory covers published procurement records from the collected sources. It includes retained records and source-reported open and upcoming statuses. Confirm deadlines with the issuing agency.</p>
  </details>
  <details id="sources" data-secondary>
    <summary>Collector health</summary>
    <p class="muted" id="source-checked">Loading source health…</p>
    <ul id="source-status"></ul>
    <a href="data/sources.json">Source health JSON</a>
  </details>
  <details id="downloads" data-secondary>
    <summary>Downloads and data notes</summary>
    <p class="muted">The bid total counts one reconciled Idaho DPW lowest submitted bid per matching solicitation. Award amounts and awardees require separate evidence.</p>
    <p class="muted">Recorded dates label bid cutoffs, bid results, or planning targets by source. Observation dates describe when this feed collected the records.</p>
    <nav class="download-links" aria-label="Public Projects downloads">
      <a href="data/opportunities.json">Procurement records JSON</a>
      <a href="data/sources.json">Source health JSON</a>
    </nav>
  </details>
  <details id="rss" data-secondary>
    <summary>RSS feeds</summary>
<div class="feeds">
<a href="feeds/all-public-projects.xml">All opportunities</a><a href="feeds/treasure-valley.xml">Treasure Valley</a><a href="feeds/construction.xml">Construction</a><a href="feeds/building-projects.xml">Building projects</a><a href="feeds/materials-equipment.xml">Materials & equipment</a><a href="feeds/design-rfq.xml">Design / RFQ</a><a href="feeds/closing-14-days.xml">Closing 14 days</a><a href="feeds/new-this-week.xml">New this week</a><a href="feeds/awards.xml">Awards / bid results</a><a href="feeds/early-opportunities.xml">Early opportunities</a>
</div>
  </details>
</section>
</main>
<script>
/* Shared record helpers. */
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const currency = new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'});
function money(value){
  if(value==null || value==='' || !Number.isFinite(Number(value))) return '—';
  return currency.format(Number(value));
}
let data=[],sortKey='score',sortDirection='desc',generatedAt='';

function dateValue(value){if(!value)return 0;const s=String(value).slice(0,10);const t=Date.parse(/^\d{4}-\d{2}-\d{2}$/.test(s)?s+'T00:00:00':value);return Number.isNaN(t)?0:t}
function dayStart(d=new Date()){return new Date(d.getFullYear(),d.getMonth(),d.getDate()).getTime()}
function isOpen(r){return !['BID_RESULTS','AWARDED','CLOSED'].includes(String(r.stage||'').toUpperCase()) && !['RESULTS','CLOSED','AWARDED','DEADLINE_PASSED'].includes(String(r.status||'').toUpperCase())}
function isResult(r){return ['BID_RESULTS','AWARDED'].includes(String(r.stage||'').toUpperCase()) || ['RESULTS','AWARDED'].includes(String(r.status||'').toUpperCase())}
function treasureValley(r){return /boise|meridian|nampa|caldwell|eagle|kuna|star|garden city|middleton|ada county|canyon county/i.test([r.location,r.title,r.description].join(' '))}
function bidderText(r){return (r.bidders||[]).map(b=>`${b.contractor||''} ${b.base_bid??''}`).join(' ')}
function searchText(r){return [r.title,r.description,r.agency,r.source,r.location,r.stage,r.status,r.solicitation_type,r.solicitation_number,r.category,r.contact,bidderText(r)].join(' ').toLowerCase()}
function uniq(key){return [...new Set(data.map(r=>r[key]).filter(Boolean))].sort((a,b)=>String(a).localeCompare(String(b),undefined,{numeric:true,sensitivity:'base'}))}
function fill(id,key){const el=document.getElementById(id);uniq(key).forEach(v=>el.insertAdjacentHTML('beforeend',`<option value="${esc(v)}">${esc(v)}</option>`))}

function dateWindow(){
 const preset=document.getElementById('datePreset').value,from=document.getElementById('dateFrom').value,to=document.getElementById('dateTo').value,today=dayStart();
 let lo=from?dateValue(from):null,hi=to?dateValue(to)+86399999:null;
 if(preset){const day=86400000;if(preset==='next7'){lo=today;hi=today+7*day-1}else if(preset==='next14'){lo=today;hi=today+14*day-1}else if(preset==='next30'){lo=today;hi=today+30*day-1}else if(preset==='last7'){lo=today-6*day;hi=today+day-1}else if(preset==='last30'){lo=today-29*day;hi=today+day-1}else if(preset==='last90'){lo=today-89*day;hi=today+day-1}}
 return {lo,hi};
}
function passesDate(r){const field=document.getElementById('dateField').value,{lo,hi}=dateWindow();if(lo==null&&hi==null)return true;const v=dateValue(r[field]);if(!v)return false;return (lo==null||v>=lo)&&(hi==null||v<=hi)}

function sortValue(r,key){
 if(key==='score'||key==='estimated_value')return Number(r[key]??-1);
 if(key==='bidders')return (r.bidders||[]).length;
 if(['due_date','posted_date','first_seen'].includes(key))return dateValue(r[key]);
 return String(r[key]??'').trim().toLowerCase();
}
function compareRows(a,b){const av=sortValue(a,sortKey),bv=sortValue(b,sortKey);let cmp;if(typeof av==='number'&&typeof bv==='number')cmp=av-bv;else cmp=String(av).localeCompare(String(bv),undefined,{numeric:true,sensitivity:'base'});if(cmp===0&&sortKey!=='score')cmp=Number(a.score||0)-Number(b.score||0);return sortDirection==='asc'?cmp:-cmp}
function updateSortHeaders(){document.querySelectorAll('th.sortable').forEach(th=>{const active=th.dataset.sort===sortKey;th.classList.toggle('active',active);th.querySelector('.sort-arrow').textContent=active?(sortDirection==='asc'?'▲':'▼'):'';th.setAttribute('aria-sort',active?(sortDirection==='asc'?'ascending':'descending'):'none')})}
function bidderSummary(r){
  const bids=r.bidders||[];
  if(!bids.length) return '—';
  const lead=bids.filter(b=>bidCents(b.base_bid)!==null).sort((a,b)=>Number(a.base_bid)-Number(b.base_bid))[0];
  return `<strong>${bids.length}</strong>${lead?`<small>Lowest submitted: ${esc(lead.contractor||'')} ${money(lead.base_bid)}</small>`:''}`;
}

// Pagination and complete filtered CSV adapted from draft PR #11,
// scout/public-project-reporting-labels at 49bc8096276a6a6d04b0faf9fdef31258dde45b1.
function mountainTimestamp(raw){
 if(!raw)return 'Not recorded';
 const d=new Date(raw);if(!Number.isFinite(d.getTime()))return 'Not recorded';
 return new Intl.DateTimeFormat('en-US',{timeZone:'America/Boise',dateStyle:'medium',timeStyle:'short'}).format(d)+' Mountain';
}
function deadlineKind(r){
 if(!r.due_date)return 'Date not recorded';
 if(r.source==='Idaho DPW' && r.stage==='CMGC_SOLICITATION')return 'Proposal deadline';
 if(r.source==='Idaho Purchasing')return 'Planning target (not a bid deadline)';
 if(r.stage==='BID_RESULTS')return 'Bid date on result';
 if(r.source==='Idaho DPW')return 'Recorded bid date';
 if(['City of Boise','Ada County','ACHD'].includes(r.source))return 'Recorded bid cutoff';
 return 'Recorded source date';
}
function dueEvidence(r,asOf){
 const kind=deadlineKind(r);
 if(!r.due_date||!asOf||!Number.isFinite(new Date(asOf).getTime()))return kind;
 const localDay=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Boise',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date(asOf));
 const iso=['year','month','day'].map(k=>localDay.find(p=>p.type===k)?.value||'').join('-');
 return r.due_date<iso && ['Recorded bid date','Recorded bid cutoff'].includes(kind) ? kind+' · past at snapshot; verify with source' : kind;
}
function postedEvidence(r){
 if(!r.posted_date)return 'No posted date recorded';
 if(r.source==='Idaho Purchasing')return 'Planning record created';
 if(r.source==='City of Boise')return 'Reported event opening';
 if(r.source==='ACHD')return 'Reported release date';
 return 'Source-reported date';
}
function seenEvidence(r,asOf){
 if(!r.last_seen)return 'Observation not recorded';
 if(r.last_seen===asOf)return 'Seen in this snapshot';
 return 'Retained; last observed '+mountainTimestamp(r.last_seen);
}
function stageEvidence(r){
 if(r.source==='Idaho DPW' && r.stage==='CMGC_SOLICITATION' && r.status==='DEADLINE_PASSED')return 'Proposal deadline passed. Outcome unverified.';
 if(r.source==='Idaho DPW' && r.stage==='CMGC_SOLICITATION')return 'CM/GC services solicitation. No contractor selection or award established.';
 if(r.source==='Idaho Purchasing' && /^(PADD|PA)\b/i.test(r.title||''))return 'Informational agreement; not a call for bids';
 if(r.stage==='BID_RESULTS')return 'Bid result; not award evidence';
 if(r.source==='Idaho Purchasing' && r.stage==='AWARDED' && r.status==='COMPLETED')return 'Source status completed; award unverified';
 if(r.stage==='AWARDED')return 'Award reported; no awardee verified here';
 return '';
}
function amountEvidence(r){
 if(r.estimated_value==null||r.estimated_value==='')return '';
 return r.source==='Idaho DPW'&&r.stage==='BID_RESULTS'?'Lowest parsed submitted bid; not an award':'Source-reported value';
}

function filteredRows(){
 const q=document.getElementById('search').value.trim().toLowerCase(),view=document.getElementById('view').value,source=document.getElementById('source').value,stage=document.getElementById('stage').value,category=document.getElementById('category').value,type=document.getElementById('type').value,minScore=Number(document.getElementById('minScore').value);
 return data.filter(r=>(!q||searchText(r).includes(q))&&(!view||(view==='open'?isOpen(r):isResult(r)))&&(!source||r.source===source)&&(!stage||r.stage===stage)&&(!category||r.category===category)&&(!type||r.solicitation_type===type)&&Number(r.score||0)>=minScore&&passesDate(r)).sort(compareRows);
}
function csvCell(value){
 let text=value==null?'':String(value);
 // Neutralize spreadsheet formula triggers, including after whitespace or controls.
 if(typeof value!=='number' && (/^[\s\p{Cc}\p{Cf}]*[=+\-@＝＋－＠]/u.test(text) || /^[\t\r\n]/.test(text)))text="'"+text;
 return '"'+text.replace(/"/g,'""')+'"';
}
function exportRowsCsv(rows,asOf){
 const headers=['Stable ID','Source','Agency','Title','Location','Solicitation number','Stored stage','Stored status','Category','Heuristic score','Recorded date','Recorded date type','Source posted date','Posted date type','First observed UTC','Last observed UTC','Snapshot UTC','Official project URL','Bidder count','Reported value','Reported value meaning','Stage evidence'];
 const values=rows.map(r=>[r.id,r.source,r.agency,r.title,r.location,r.solicitation_number,r.stage,r.status,r.category,r.score,r.due_date,deadlineKind(r),r.posted_date,postedEvidence(r),r.first_seen,r.last_seen,asOf,RecordView.safeUrl(r.url)||'',(r.bidders||[]).length,r.estimated_value,amountEvidence(r),stageEvidence(r)]);
 return [headers,...values].map(row=>row.map(csvCell).join(',')).join('\r\n')+'\r\n';
}
function downloadFilteredCsv(){
 const rows=filteredRows();if(!rows.length)return;
 const url=URL.createObjectURL(new Blob(['\uFEFF',exportRowsCsv(rows,generatedAt)],{type:'text/csv;charset=utf-8'}));
 const a=document.createElement('a');
 a.href=url;a.download='idaho-public-projects-'+(generatedAt||'snapshot').slice(0,10)+'.csv';
 document.body.appendChild(a);
 try{a.click();}finally{a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000)}
}
let pageNumber=1;
function resetPageAndRender(){pageNumber=1;render()}
function projectTitleHtml(record){
 const primary=projectEvidence(record)[0];
 const title=esc(record.title||'Untitled project');
 const official=primary?`<a href="${esc(primary.url)}" target="_blank" rel="noopener noreferrer">${title}</a><small class="evidence-kind">${esc(primary.label)}</small>`:`<span>${title}</span><small class="evidence-kind">Official link unavailable</small>`;
 return `${official}<a class="record-detail-link" href="project.html?id=${encodeURIComponent(record.id)}">View full details</a>`;
}
function bidCents(value){
  if(typeof value!=='number' && (typeof value!=='string' || !value.trim())) return null;
  const number=Number(value);
  const cents=Math.round(number*100);
  return number>=0 && Number.isSafeInteger(cents) && Math.abs(number*100-cents)<.0001 ? cents : null;
}
function submittedBidSummary(rows){
  const comparable=new Map();
  for(const record of rows){
    if(record.source!=='Idaho DPW' || record.stage!=='BID_RESULTS') continue;
    const agency=String(record.agency??'').trim().replace(/\s+/g,' ').toLowerCase();
    const solicitation=String(record.solicitation_number??'').trim().replace(/\s+/g,' ').toLowerCase();
    if(!agency || !solicitation) continue;
    const reported=bidCents(record.estimated_value);
    const bids=(record.bidders||[]).map(bid=>bidCents(bid.base_bid)).filter(amount=>amount!==null);
    if(reported===null || !bids.length || reported!==Math.min(...bids)) continue;
    const key=JSON.stringify([agency,solicitation]);
    if(!comparable.has(key)) comparable.set(key,reported);
    else if(comparable.get(key)!==reported) comparable.set(key,null);
  }
  const known=[...comparable.values()].filter(amount=>amount!==null);
  return {count:known.length,cents:known.reduce((sum,amount)=>sum+amount,0)};
}
function renderSummary(rows){
  const open=rows.filter(isOpen);
  const results=rows.filter(isResult);
  const bids=submittedBidSummary(rows);
  document.getElementById('matchingTotal').textContent=rows.length.toLocaleString();
  document.getElementById('openCount').textContent=open.length.toLocaleString();
  document.getElementById('openBreakdown').textContent=
    open.filter(r=>r.stage==='OPEN_BID').length.toLocaleString()+' recorded open bids';
  document.getElementById('resultsCount').textContent=results.length.toLocaleString();
  document.getElementById('resultBreakdown').textContent=
    results.filter(r=>r.stage==='BID_RESULTS').length.toLocaleString()+' bid results';
  document.getElementById('closedCount').textContent=(rows.length-open.length-results.length).toLocaleString();
  document.getElementById('tvCount').textContent=open.filter(treasureValley).length.toLocaleString();
  document.getElementById('buildingCount').textContent=open.filter(r=>r.category==='BUILDING').length.toLocaleString();
  document.getElementById('bidTotal').textContent=bids.count?currency.format(bids.cents/100):'—';
  document.getElementById('bidCoverage').textContent=
    bids.count.toLocaleString()+' verified low bids across '+rows.length.toLocaleString()+' matching records';
}
function updateAdvancedFilterSummary(){
  const active=[];
  const field=document.getElementById('dateField');
  const preset=document.getElementById('datePreset');
  const from=document.getElementById('dateFrom').value;
  const to=document.getElementById('dateTo').value;
  const score=Number(document.getElementById('minScore').value);
  if(preset.value) active.push(field.selectedOptions[0].textContent.replace('Filter by ','')+' · '+preset.selectedOptions[0].textContent);
  else if(from || to) active.push(field.selectedOptions[0].textContent.replace('Filter by ','')+' · '+[from,to].filter(Boolean).join(' to '));
  if(score) active.push('Minimum score '+score);
  const summary=document.getElementById('active-filters');
  summary.textContent=active.join(' · ');
  summary.hidden=!active.length;
}
function resultCell(label, content, className=''){
  return `<td role="cell" data-label="${label}" class="${className}"><div>${content}</div></td>`;
}
function dateCell(value, evidence){
  return `${esc(value||'—')}<small>${esc(evidence)}</small>`;
}
function render(){
  const rows=filteredRows();
  const page=RecordView.pageWindow(rows.length,document.getElementById('page-size').value,pageNumber);
  pageNumber=page.page;
  const start=page.start,visible=rows.slice(start,page.end);
  document.getElementById('prev-page').disabled=pageNumber<=1;
  document.getElementById('next-page').disabled=pageNumber>=page.pages;
  document.getElementById('page-summary').textContent=`Page ${pageNumber} of ${page.pages}`;
  document.getElementById('export-csv').disabled=!rows.length;
  document.getElementById('mobile-sort').value=`${sortKey}:${sortDirection}`;
  updateSortHeaders();
  renderSummary(rows);
  updateAdvancedFilterSummary();
  document.getElementById('count').textContent=`Published: ${data.length.toLocaleString()} · Matching: ${rows.length.toLocaleString()} · Shown: ${rows.length?`${start+1}–${start+visible.length}`:'0'}`;
  if(!rows.length){
    document.getElementById('rows').innerHTML='<tr><td colspan="12" class="empty">No projects match the current filters.</td></tr>';
    return;
  }
  document.getElementById('rows').innerHTML=visible.map(r=>`<tr role="row" data-project-id="${esc(r.id)}">
    ${resultCell('Score',`<strong>${esc(r.score??'—')}</strong>`,'score')}
    ${resultCell('Recorded date',dateCell(r.due_date,dueEvidence(r,generatedAt)),'date')}
    ${resultCell('Posted',dateCell(r.posted_date,postedEvidence(r)),'date')}
    ${resultCell('Agency',`${esc(r.agency||'—')}<small>${esc(r.source||'')}</small>`)}
    ${resultCell('Project / Location',`${projectTitleHtml(r)}<div>${esc(r.location||'')}</div><div class="desc">${esc((r.description||'').slice(0,220))}</div>`,'project')}
    ${resultCell('Stage',`<span class="badge">${esc(String(r.stage||'—').replaceAll('_',' '))}</span><small>${esc(stageEvidence(r)||r.status||'')}</small>`)}
    ${resultCell('Type',esc(String(r.solicitation_type||'—').replaceAll('_',' ')))}
    ${resultCell('Number',esc(r.solicitation_number||'—'))}
    ${resultCell('Category',esc(r.category||'—'))}
    ${resultCell('Reported amount',`${money(r.estimated_value)}<small>${esc(amountEvidence(r))}</small>`,'money')}
    ${resultCell('Bidders',bidderSummary(r),'num')}
    ${resultCell('First observed',dateCell((r.first_seen||'').slice(0,10),seenEvidence(r,generatedAt)),'date')}
  </tr>`).join('');
}

function resetFilters(){['search','view','source','stage','category','type','datePreset','dateFrom','dateTo'].forEach(id=>document.getElementById(id).value='');document.getElementById('dateField').value='due_date';document.getElementById('minScore').value='0';resetPageAndRender()}
async function boot(){
  const response=await fetch('data/opportunities.json?'+Date.now());
  if(!response.ok) throw Error('Project snapshot unavailable');
  const payload=await response.json();
  if(!Array.isArray(payload.opportunities)||!payload.generated_at) throw Error('Invalid project snapshot');
  data=payload.opportunities;
  generatedAt=payload.generated_at;
  fill('source','source');
  fill('stage','stage');
  fill('category','category');
  fill('type','solicitation_type');
  document.getElementById('total').textContent=data.length.toLocaleString();
  const snapshot=document.getElementById('updated');
  snapshot.textContent=mountainTimestamp(generatedAt);
  if(Number.isFinite(Date.parse(generatedAt))) snapshot.dateTime=generatedAt;
  render();
}
async function loadSourceHealth(){
  const checked=document.getElementById('source-checked');
  try {
    const response=await fetch('data/sources.json',{cache:'no-cache'});
    if(!response.ok) throw Error('Source health unavailable');
    const payload=await response.json();
    if(!Array.isArray(payload.collector_status)) throw Error('Source health unavailable');
    checked.textContent='Health snapshot · '+mountainTimestamp(payload.generated_at);
    const status=document.getElementById('source-status');
    for(const source of payload.collector_status){
      const item=document.createElement('li');
      item.textContent=[source.source,source.status,
        Number.isInteger(source.records_seen)?source.records_seen.toLocaleString()+' seen':'',
        Number.isInteger(source.qualifying_records)?source.qualifying_records.toLocaleString()+' qualified':'',
        source.note].filter(Boolean).join(' · ');
      status.append(item);
    }
  } catch (_) {
    checked.textContent='Source health is unavailable.';
  }
}
const appearance=document.getElementById('appearance');
appearance.value=document.documentElement.dataset.theme||'system';
appearance.addEventListener('change',()=>{
  document.documentElement.dataset.theme=appearance.value;
  try { localStorage.setItem('idaho-public-projects-appearance',appearance.value); } catch (_) {}
});
const sortSelect=document.getElementById('mobile-sort');
for(const header of document.querySelectorAll('th.sortable')){
  const key=header.dataset.sort;
  const label=header.getAttribute('aria-label');
  for(const direction of ['desc','asc']){
    const option=document.createElement('option');
    option.value=`${key}:${direction}`;
    option.textContent=`${label} · ${direction==='desc'?'descending':'ascending'}`;
    sortSelect.add(option);
  }
}
sortSelect.addEventListener('change',()=>{
  [sortKey,sortDirection]=sortSelect.value.split(':');
  resetPageAndRender();
});
function openLinkedSection(){
  const section=document.getElementById(location.hash.slice(1));
  if(section?.matches('details[data-secondary]')) section.open=true;
}
window.addEventListener('hashchange',openLinkedSection);
openLinkedSection();
loadSourceHealth();
['search'].forEach(id=>document.getElementById(id).addEventListener('input',resetPageAndRender));['view','source','stage','category','type','dateField','datePreset','dateFrom','dateTo','minScore'].forEach(id=>document.getElementById(id).addEventListener('change',resetPageAndRender));document.getElementById('reset').addEventListener('click',resetFilters);document.querySelectorAll('th.sortable').forEach(th=>th.addEventListener('click',()=>{const next=th.dataset.sort;if(sortKey===next)sortDirection=sortDirection==='asc'?'desc':'asc';else{sortKey=next;sortDirection=['score','due_date','posted_date','estimated_value','bidders','first_seen'].includes(next)?'desc':'asc'}resetPageAndRender()}));
document.getElementById('prev-page').addEventListener('click',()=>{pageNumber--;render()});
document.getElementById('next-page').addEventListener('click',()=>{pageNumber++;render()});
document.getElementById('page-size').addEventListener('change',resetPageAndRender);
document.getElementById('export-csv').addEventListener('click',downloadFilteredCsv);
boot().catch(err=>{document.getElementById('count').textContent='Record counts unavailable';document.getElementById('updated').textContent='Unable to load project data';document.getElementById('rows').innerHTML=`<tr><td colspan="12" class="empty">${esc(err.message||err)}</td></tr>`});
</script>
</body></html>'''


HTML = HTML.replace("/* Shared record helpers. */", RECORD_VIEW_JS + "\n" + PROJECT_LINKS_JS)

def write(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(HTML, encoding="utf-8")
    (path.parent / "project.html").write_text(DETAIL_HTML, encoding="utf-8")
