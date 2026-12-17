"""Local procurement details using only the already published record snapshot."""
from pathlib import Path

RECORD_VIEW_JS = Path(__file__).with_name("record_view.js").read_text(encoding="utf-8")

PROJECT_LINKS_JS = r'''
function projectEvidence(record){
  const canonical=RecordView.safeUrl(record.url);
  if(record.source==='Idaho DPW' && record.stage==='CMGC_SOLICITATION'){
    return RecordView.links([
      {url:canonical,kind:'record'},
      {url:record.details_url,kind:'report',note:'DPW addendum'},
      {url:'https://dpw.idaho.gov/construction/',kind:'listing',note:'See Construction Manager/General Contractor Services.'}
    ].filter(item=>item.kind!=='record'||item.url!=='https://dpw.idaho.gov/construction/'));
  }
  const listing=['City of Boise','Idaho Purchasing'].includes(record.source)
    || (canonical && /\/construction\/?$/i.test(new URL(canonical).pathname));
  return RecordView.links([
    {url:listing?null:record.details_url,kind:'record'},
    {url:canonical,kind:listing?'listing':'record',note:listing?'Find the recorded project title or solicitation number in this official listing.':''}
  ]);
}
'''

DETAIL_HTML = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Project details · Idaho Public Project Intelligence</title>
<style>
:root{font-family:system-ui,sans-serif;color:#172033;background:#f5f7fb}*{box-sizing:border-box}body{margin:0}header{background:#172033;padding:24px}header a{color:#fff}main{max-width:1100px;margin:auto;padding:24px}article{background:#fff;border:1px solid #dfe5ee;border-radius:12px;padding:24px;margin-top:20px}h1{font-size:1.8rem;line-height:1.25;overflow-wrap:anywhere}a{color:#175cd3}.muted{color:#667085}.record-evidence{display:flex;flex-wrap:wrap;gap:1rem}.record-evidence small{display:block;max-width:30rem;margin-top:.3rem}dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}dl>div{min-width:0;border-bottom:1px solid #e1e6ef;padding:.5rem 0}dt{font-weight:700;color:#475467}dd{margin:.35rem 0 0;overflow-wrap:anywhere;white-space:pre-wrap}dd dl{display:block;margin:.5rem 0}ul{padding-left:1.25rem}.full-description{white-space:pre-wrap;overflow-wrap:anywhere}summary{cursor:pointer;padding:12px 0;font-weight:700}#bidder-list>li{border-bottom:1px solid #e1e6ef;margin-bottom:1rem}#all-fields{display:block}@media(max-width:640px){main,article{padding:16px}dl{grid-template-columns:1fr}}
</style></head><body>
<header><a href="index.html">Idaho Public Project Intelligence</a></header>
<main><a href="index.html">Back to project explorer</a><article>
<p id="record-status" role="status">Loading the published project…</p><h1 id="record-title" hidden></h1>
<p class="muted" id="record-context"></p><div id="record-evidence" class="record-evidence" aria-label="Official evidence"></div>
<h2>Full project description</h2><p id="record-description" class="full-description"></p>
<dl id="record-fields"></dl>
<section><h2>Reported bidders</h2><p class="muted">Submitted bids do not establish an award or a contract. Values and bidder names are reproduced as collected.</p><div id="bidder-details"></div></section>
<details id="all-recorded-fields" hidden><summary>All published fields</summary><dl id="all-fields"></dl></details>
</article></main>
<script>
/* Shared record helpers. */
async function showProject(){
  const get=id=>document.getElementById(id),id=new URLSearchParams(location.search).get('id');
  if(!id){get('record-status').textContent='Choose a project from the dashboard to see its details.';return;}
  const response=await fetch('data/opportunities.json',{cache:'no-cache'});
  if(!response.ok)throw Error('Project snapshot unavailable');
  const payload=await response.json(),record=(payload.opportunities||[]).find(row=>row.id===id);
  if(!record){get('record-status').textContent='This project is not in the published snapshot. Return to the project explorer to find an available record.';return;}
  get('record-title').textContent=RecordView.publicText(record.title||record.solicitation_number)||'Project details';get('record-title').hidden=false;
  document.title=get('record-title').textContent+' · Idaho Public Project Intelligence';
  get('record-status').textContent='Published procurement record · '+(record.stage||'Stage unreported');
  get('record-context').textContent='Snapshot '+(payload.generated_at||'date unavailable')+'. Last observed '+(record.last_seen||'date unavailable')+'. Retained records and open-view membership do not confirm a currently active bid; source coverage outside the collected scope is unknown.';
  RecordView.appendLinks(get('record-evidence'),projectEvidence(record));
  get('record-description').textContent=RecordView.publicText(record.description)||'Not reported';
  const planning=record.source==='Idaho Purchasing',result=['BID_RESULTS','AWARDED'].includes(record.stage);
  const cmgc=record.source==='Idaho DPW' && record.stage==='CMGC_SOLICITATION';
  const dateLabel=cmgc?'Proposal deadline':planning?'Procurement planning target':result?'Reported bid / result date':'Reported bid cutoff';
  const amount=record.estimated_value==null?null:new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'}).format(record.estimated_value);
  RecordView.fields(get('record-fields'),[
    ['Stable record ID',record.id],['Source',record.source],['Agency',record.agency],['Location',record.location],
    ['Solicitation number',record.solicitation_number],['Solicitation type',record.solicitation_type],['Stored stage',record.stage],['Stored status',record.status],['Category',record.category],
    [dateLabel,record.due_date],[planning?'Planning record created':'Source posted date',record.posted_date],
    [planning?'Planned procurement start':'Reported event opening',record.open_date],['Source update date',record.updated_date],
    ['First observed',record.first_seen],['Last observed',record.last_seen],['Source-reported value',amount],
    ['Value meaning',record.source==='Idaho DPW'&&record.stage==='BID_RESULTS'?'Lowest parsed submitted bid; not an award':'Source-reported estimate or value'],
    ['Procurement contact',record.contact],['Heuristic opportunity score',record.score]
  ]);
  RecordView.appendValue(get('bidder-details'),record.bidders||[]);
  RecordView.fields(get('all-fields'),Object.entries(record).map(([key,value])=>[RecordView.label(key),value]));
  get('all-recorded-fields').hidden=false;
}
showProject().catch(()=>{document.getElementById('record-status').textContent='The project snapshot could not be loaded. Return to the project explorer to try again.';});
</script></body></html>'''.replace("/* Shared record helpers. */", RECORD_VIEW_JS + "\n" + PROJECT_LINKS_JS)
