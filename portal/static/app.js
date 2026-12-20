"use strict";
const REPO = "https://github.com/digitaldaimyo/K12Set";
const API = "https://api.github.com/repos/digitaldaimyo/K12Set";
const $ = id => document.getElementById(id);
const fmt = n => Number(n).toLocaleString("en-US");
const labels = {direct_instruction:"Direct instruction",worked_application:"Worked application",controlled_application:"Controlled application",contextual_reading:"Authentic reading",reinforcement:"Reinforcement",integration:"Integration"};
const armNames = {A:"Random",B:"Grade ↑",C:"Spiral",D:"Grade ↓",E:"Difficulty",F:"Graph-ready"};
const gateNames = ["Design & offline engineering","Source feasibility","Protected preflight","Pilot production","Freeze & development","Confirmation","Release & extensions"];
const gateNotes = ["Review engineering evidence and outstanding I01 semantic review.","Approve only finite source-metadata scope after evidence.","Review protected stores, calibration and content scope.","Authorize reviewed full pilot construction.","Approve exact disjoint manifests and development protocol.","Approve preregistration and sealed final access.","Approve specific rights-reviewed artifacts."];
const textKeys = ["reviewer","boundary_case","counterexample","rationale","proposed_revision"];
const dispositions = ["accept","revise","needs_expert","defer"];
let data, livePR, activeRow, drafts = {}, storageKey, view = "overview", localStorageOK = true;
const el = (tag,cls,txt) => {const n=document.createElement(tag);if(cls)n.className=cls;if(txt!==undefined)n.textContent=txt;return n;};
const link=(text,url,cls="")=>{const a=el("a",cls,text);a.href=url;a.target="_blank";a.rel="noopener noreferrer";return a;};
const status=(text,cls="neutral")=>el("span","status "+cls,text);
function reset(node){node.replaceChildren();}
function action(text,fn,cls="secondary"){const b=el("button",cls,text);b.type="button";b.addEventListener("click",fn);return b;}
function show(name){
  view=name;document.querySelectorAll(".view").forEach(n=>n.classList.toggle("hidden",n.id!==name));
  document.querySelectorAll(".tab").forEach(n=>{const active=n.dataset.view===name;n.classList.toggle("active",active);if(active)n.setAttribute("aria-current","page");else n.removeAttribute("aria-current");});
  if(name==="reviews") renderReviews();
  if(name==="roadmap") renderRoadmap();
}
function humanState(){return livePR?.state || data.checkpoint.source.state;}
function clearLiveLabel(){ $("connection").textContent="Saved checkpoint"; $("connection").title="GitHub could not be reached; PR state may be stale."; }
async function refreshGitHub(){
  $("refresh").disabled=true;
  $("connection").textContent="Refreshing…";
  const controller=new AbortController(), timer=setTimeout(()=>controller.abort(),8000);
  try{
    const id=data.checkpoint.source.pr;
    const response=await fetch(API+"/pulls/"+id,{signal:controller.signal,cache:"no-store",headers:{Accept:"application/vnd.github+json"}});
    if(!response.ok)throw new Error("GitHub status unavailable");
    const p=await response.json();
    if(p.number!==id||!["open","closed"].includes(p.state)||typeof p.head?.sha!=="string")throw new Error("Unexpected PR");
    livePR={state:p.merged_at?"merged":p.state,sha:p.head.sha,updated:p.updated_at,draft:p.draft};
    $("connection").textContent="GitHub connected";$("connection").title="PR status refreshed "+new Date().toLocaleString();
  }catch(_){livePR=null;clearLiveLabel();}
  finally{clearTimeout(timer);$("refresh").disabled=false;renderOverview();}
  refreshOwnerIssues();
}
async function refreshOwnerIssues(){
  const host=$("owner-issues");reset(host);
  host.append(el("p","subtle","Checking public issue assignments…"));
  const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),8000);
  try{
    const response=await fetch(API+"/issues?state=open&assignee=digitaldaimyo&per_page=100",{signal:controller.signal,cache:"no-store",headers:{Accept:"application/vnd.github+json"}});
    if(!response.ok)throw Error("Unavailable");
    const items=await response.json();
    if(!Array.isArray(items))throw Error("Invalid issue response");
    reset(host);const issues=items.filter(i=>!i.pull_request&&i.state==="open"&&Number.isInteger(i.number)&&typeof i.title==="string");
    if(!issues.length)host.append(el("p","subtle","No open owner-assigned issues returned by GitHub."));
    for(const issue of issues){
      const row=el("div","issue-row");
      row.append(link("#"+issue.number+" · "+issue.title.slice(0,200),REPO+"/issues/"+issue.number),el("small","",issue.updated_at?new Date(issue.updated_at).toLocaleDateString():"Open"));host.append(row);
    }
    if(items.length===100)host.append(el("p","subtle","Showing the first 100 returned records. Open GitHub for the full queue."));
  }catch(_){reset(host);host.append(el("p","subtle","Live issue queue unavailable. Use View queue to check assignments directly; zero outstanding issues is not inferred."));}
  finally{clearTimeout(timer);}
}
function metric(label,value,note,zero=false){const m=el("div","metric");m.append(el("div","label",label),el("strong",zero?"number zero":"number",value),el("span","note",note));return m;}
function inboxCard(kicker,title,description,buttons,waiting=false){
  const card=el("article","inbox-card"+(waiting?" waiting":""));card.append(status(kicker,waiting?"neutral":"amber"),el("h3","",title),el("p","",description));
  const row=el("div","action-row");row.append(...buttons);card.append(row);return card;
}
function bar(parent,label,value,max,color){
  const row=el("div","bar-row");const track=el("div","bar-track"), fill=el("div","bar-fill");
  fill.style.width=(max?Math.max(0,Math.min(100,100*value/max)):0)+"%";if(color)fill.style.background=color;track.append(fill);
  row.append(el("span","",label),track,el("strong","",fmt(value)));parent.append(row);
}
function smallStat(parent,name,value,color){const row=el("div","small-stat"), label=el("span");if(color){const d=el("span","dot");d.style.background=color;label.append(d);}label.append(document.createTextNode(name));row.append(label,el("strong","",value));parent.append(row);}
function renderOverview(){
  const {checkpoint:c,plan:p}=data;const f=c.fixture,r=c.reported_real;const sha=c.source.head_sha;
  const prUrl=REPO+"/pull/"+c.source.pr;
  const sourceUrl=REPO+"/blob/"+sha+"/"+c.source.evidence_path;
  const smokeUrl=REPO+"/blob/"+sha+"/"+c.source.smoke_path;
  const pState=humanState(), stale=livePR&&livePR.sha!==sha;
  const inbox=$("inbox");reset(inbox);
  inbox.append(inboxCard(pState==="open"?"Review requested":pState==="merged"?"Code merged":"PR closed",
    "G0 engineering · PR #"+c.source.pr,
    stale?"Branch has changed since the displayed evidence. Review the latest diff and reported checks before deciding.":pState==="open"?"Inspect the offline implementation, reported tests and fixture limitations. Review in GitHub; merging code does not approve live activity.":pState==="merged"?"Engineering code has landed. Confirm acceptance evidence separately; all live gates remain closed.":"Inspect the closed PR and any replacement before treating engineering as accepted.",
    [link("Open PR ↗",prUrl,"primary"),link("Evidence ↗",sourceUrl,"secondary")],pState!=="open"),
    inboxCard("Human review","I01 curriculum contracts",fmt(p.competencies)+" competencies and "+fmt(p.routes)+" routes await independent semantic review. Work in small batches, including counterexamples and uncertainty.",[action("Open review desk",()=>show("reviews"),"primary")]),
    inboxCard("Next gate · prepare only","G1 source feasibility","After engineering and I01 evidence, review intended uses, allowed actions, rights criteria, sample scope and resource ceilings. No grant has been issued.",[link("Gate requirements ↗",REPO+"/blob/main/docs/38_owner_decisions_and_release_gates.md","secondary"),link("Preflight plan ↗",REPO+"/blob/main/docs/19_acquisition_feasibility_and_agent_handoff.md","secondary")],true));
  $("inbox-count").textContent=(pState==="open"?"2 actionable · 1 upcoming":"1 actionable · acceptance pending");
  const m=$("metrics");reset(m);
  m.append(metric("Real documents selected",fmt(r.selected_documents)+" / "+fmt(p.slots),"Public checkpoint · production not authorized",true),
    metric("Reported tests passed",fmt(f.tests_passed),"Local Codex evidence (not independently rerun)"),
    metric("Review drafts",fmt(Object.keys(drafts).length)+" / "+fmt(data.reviews.length),"This device · not submitted"),
    metric("Fixture jobs compiled",fmt(f.planned_jobs),fmt(f.succeeded_jobs)+" simulated successes"));
  const j=$("jobs-chart");reset(j);const track=el("div","stack");
  for(const [name,n,color] of [["Simulated successes",f.succeeded_jobs,"#237b65"],["Blocked",f.blocked_jobs,"#bf8a39"],["Pending",f.pending_jobs,"#c7d6dc"]]){
    const part=el("span");part.style.width=(100*n/f.planned_jobs)+"%";part.style.background=color;part.title=name+": "+fmt(n);track.append(part);
  }j.append(track);smallStat(j,"Simulated successes",fmt(f.succeeded_jobs),"#237b65");smallStat(j,"Blocked (world evidence)",fmt(f.blocked_jobs),"#bf8a39");smallStat(j,"Pending",fmt(f.pending_jobs),"#c7d6dc");
  $("smoke-summary").textContent=fmt(f.slots_blocked_world_evidence)+" controlled slots need world evidence. Six CPU fixture arms completed "+fmt(f.updates_per_arm)+" updates each, "+fmt(f.active_labels_per_arm)+" active labels per arm.";
  const roles=$("roles-chart");reset(roles);const max=Math.max(...p.roles.map(x=>x.slots));for(const role of [...p.roles].sort((a,b)=>b.slots-a.slots))bar(roles,labels[role.role]||role.role,role.slots,max);
  const vl=$("violation-chart");reset(vl);const vmax=Math.max(...Object.values(f.violations),1);for(const a of "ABCDEF")bar(vl,a+" · "+armNames[a],f.violations[a],vmax,a==="F"?"#237b65":"#b2834b");
  const res=$("resources");reset(res);for(const [key,val] of [["Planned development items",p.dev_items],["Planned final items",p.final_items],["Real assessment items",r.assessment_items],["Estimated distinct text tokens",p.token_estimate],["Exact source items registered",p.source_items_registered],["Reported provider / source requests",r.provider_requests+" / "+r.source_requests],["Reported GPU seconds",r.gpu_seconds],["Reported project spend","$"+(r.spend_usd_micros/1e6).toFixed(2)]])smallStat(res,key,typeof val==="number"?fmt(val):val);
  const ev=$("evidence");reset(ev);for(const [title,url,caption] of [["Engineering record",sourceUrl,"Pinned "+sha.slice(0,7)+" · reported checkpoint"],["CPU smoke traces",smokeUrl,"Invented fixture; observed SGD"],["Issue and task register",REPO+"/tree/main/curriculum/handoff","Planning status"],["Operating specification",REPO+"/blob/main/docs/40_operational_governance_and_approvals.md","Approval boundaries"]]){
    const box=el("div","link-block");box.append(link(title+" ↗",url),el("small","subtle",caption));ev.append(box);
  }
  $("checkpoint-date").textContent="Evidence checkpoint: "+new Date(c.observed_at).toLocaleString()+" · "+sha.slice(0,7)+(stale?" · newer PR head detected":"")+" · PR "+pState;
}
function renderRoadmap(){
  const g=$("gates");reset(g);
  data.gates.forEach((gate,i)=>{const box=el("article","gate");box.append(status(gate.status==="not_approved"?"Not approved":gate.status,"neutral"),el("h3","",gate.id+" · "+gateNames[i]),el("p","",gateNotes[i]));g.append(box);});
  const t=$("tasks");reset(t);data.tasks.forEach(item=>{
    const report=data.checkpoint.reported_tasks[item.id],row=el("div","task"),detail=el("div");
    detail.append(el("h3","",item.id+" · "+item.name.replaceAll("_"," ")),el("p","",item.acceptance),el("div","sub-meta",item.authorization_gate+" · "+(item.depends_on.length?"Depends on "+item.depends_on.join(", "):"No prerequisite work packages")));
    row.append(detail,status(report==="reported_fixture_complete"?"Fixture reported complete":report==="review_pending"?"Review pending":item.status.replaceAll("_"," "),report==="review_pending"?"amber":report?"soft":"neutral"));t.append(row);
  });const risks=$("risks");reset(risks);data.risks.forEach(r=>{const item=el("div","task"),d=el("div");d.append(el("h3","",r.id+" · "+r.area.replaceAll("_"," ")),el("p","",r.closure_evidence),el("div","sub-meta",r.gate+" · "+r.status.replaceAll("_"," ")));item.append(d,status(r.operationally_closed?"Closed":r.severity==="B"?"Blocking gate":r.severity==="H"?"High risk":"Open","neutral"));risks.append(item);});
}
function readDrafts(){
  try{const stored=localStorage.getItem(storageKey);if(stored){const record=JSON.parse(stored);if(record.registry_sha256===data.registry_sha256)drafts=validatedDrafts(record.drafts);} }
  catch(_){localStorageOK=false;drafts={};}
}
function persist(){
  try{localStorage.setItem(storageKey,JSON.stringify({registry_sha256:data.registry_sha256,drafts}));localStorageOK=true;}
  catch(_){localStorageOK=false;}
  updateReviewProgress();renderOverview();
}
function validatedDrafts(raw){
  if(!raw||typeof raw!=="object"||Array.isArray(raw))throw Error("Invalid draft container");
  const allowed=new Map(data.reviews.map(x=>[x.id,x])),result={};
  for(const [id,d] of Object.entries(raw)){
    const row=allowed.get(id);if(!row||!d||d.object_sha256!==row.object_sha256||!dispositions.includes(d.disposition)||!["owner","subject_reviewer","other"].includes(d.capacity)||typeof d.rationale!=="string"||!d.rationale.trim())throw Error("A draft is stale or incomplete");
    for(const key of textKeys){if(typeof d[key]!=="string"||d[key].length>4000)throw Error("Invalid review text");}
    result[id]={object_sha256:row.object_sha256,disposition:d.disposition,capacity:d.capacity,reviewer:d.reviewer,boundary_case:d.boundary_case,counterexample:d.counterexample,rationale:d.rationale,proposed_revision:d.proposed_revision,saved_at:typeof d.saved_at==="string"?d.saved_at:""};
  }
  return result;
}
function updateReviewProgress(){
  const n=Object.keys(drafts).length,total=data.reviews.length;$("review-nav-count").textContent=total-n;
  $("review-progress-text").textContent=fmt(n)+" of "+fmt(total)+" drafts saved"+(!localStorageOK?" · memory only":"");
  $("review-progress-bar").style.width=(100*n/total)+"%";for(const id of ["export-json","export-csv","prepare-issue"])$(id).disabled=n===0;
}
function filteredRows(){
  const query=$("search").value.trim().toLowerCase(),kind=$("kind-filter").value,grade=$("grade-filter").value,st=$("status-filter").value;
  return data.reviews.filter(r=>(kind==="all"||r.kind===kind)&&(grade==="all"||String(r.grade)===grade)&&(st==="all"||(st==="draft")===Boolean(drafts[r.id]))&&(!query||[r.target,r.title,r.domain,r.group,r.route,r.outcome,...r.constituents.map(c=>c.title)].join(" ").toLowerCase().includes(query)));
}
function renderReviews(){
  updateReviewProgress();const rows=filteredRows(),list=$("review-items");reset(list);$("list-count").textContent=fmt(rows.length)+" matching reviews";
  rows.forEach(row=>{const b=el("button","review-item"+(activeRow?.id===row.id?" selected":""));b.type="button";b.dataset.reviewId=row.id;
    b.append(el("strong","",row.title));const meta=el("div","item-meta");meta.append(el("small","",(row.grade===0?"K":"Grade "+row.grade)+" · "+(row.kind==="route"?row.group+" / "+row.route:"Competency")));if(drafts[row.id])meta.append(el("span","draft-dot","✓ Draft"));b.append(meta);b.addEventListener("click",()=>selectRow(row,true));list.append(b);});
  if(!activeRow||!rows.some(x=>x.id===activeRow.id)){
    activeRow=rows[0]||null;renderDetail();if(activeRow){const first=list.querySelector("button");first?.classList.add("selected");}
  }
  if(!rows.length)list.append(el("p","subtle","No matches. Change filters to continue."));
}
function selectRow(row,scroll){activeRow=row;renderReviews();renderDetail();if(scroll&&matchMedia("(max-width:640px)").matches)$("review-detail").scrollIntoView({behavior:"smooth",block:"start"});}
function field(dl,label,value){
  dl.append(el("dt","",label));const d=el("dd");if(Array.isArray(value)){const u=el("ul");value.forEach(x=>u.append(el("li","",x)));d.append(u);}else d.textContent=value;dl.append(d);
}
function renderDetail(){
  const node=$("review-detail");reset(node);$("save-message").textContent="";
  if(!activeRow){node.append(el("p","subtle","Choose a review from the list."));$("review-form").classList.add("hidden");return;}
  const r=activeRow;const d=drafts[r.id];const tags=el("div","tags");
  tags.append(status(r.kind==="route"?"Dependency route":"Competency","soft"),status(r.grade===0?"Kindergarten":"Grade "+r.grade),status(r.domain),status(d?"Draft saved":"Unreviewed",d?"green":"amber"));
  node.append(tags,el("h3","",r.title),el("p","subtle",r.target+" · revision "+r.revision));
  const dl=el("dl");field(dl,"Learning outcome",r.outcome);field(dl,"Conditions",r.conditions);field(dl,"Evidence",r.evidence);field(dl,"Exclusions",r.exclusions);
  if(r.kind==="route"){field(dl,"Requirement group / alternative",r.group+" / "+r.route);field(dl,"Group rationale",r.rationale);field(dl,"All required constituents",r.constituents.map(c=>c.title+" ("+(c.grade===0?"K":"Grade "+c.grade)+")"));field(dl,"Review question","Are all these capabilities necessary for this route? Can an alternative independent route achieve the target? Consider demands rather than grade placement.");}
  else field(dl,"Review question","Is the competency measurable, atomic enough, accurately scoped and appropriately placed? Consider its boundaries and exclusions.");
  node.append(dl,el("code","",r.object_sha256));
  $("review-form").classList.remove("hidden");$("reviewer").value=d?.reviewer||"";$("review-capacity").value=d?.capacity||"owner";$("disposition").value=d?.disposition||"";$("boundary").value=d?.boundary_case||"";$("counterexample").value=d?.counterexample||"";$("rationale").value=d?.rationale||"";$("revision").value=d?.proposed_revision||"";$("clear-review").disabled=!d;
}
function saveReview(event){
  event.preventDefault();if(!activeRow)return;
  const rationale=$("rationale").value.trim();if(!rationale){$("save-message").textContent="Please enter a rationale.";return;}
  const d={object_sha256:activeRow.object_sha256,reviewer:$("reviewer").value.trim(),capacity:$("review-capacity").value,disposition:$("disposition").value,boundary_case:$("boundary").value.trim(),counterexample:$("counterexample").value.trim(),rationale,proposed_revision:$("revision").value.trim(),saved_at:new Date().toISOString()};
  if(!dispositions.includes(d.disposition))return;drafts[activeRow.id]=d;persist();renderReviews();renderDetail();$("save-message").textContent=localStorageOK?"Draft saved on this device.":"Draft saved in memory only; export now.";
}
function nextReview(){
  const index=activeRow?data.reviews.findIndex(r=>r.id===activeRow.id):-1,ordered=[...data.reviews.slice(index+1),...data.reviews.slice(0,index+1)];
  const row=ordered.find(r=>!drafts[r.id]);if(!row){$("export-status").textContent="All reviews have drafts. Export for agent validation.";return;}
  $("search").value="";$("kind-filter").value="all";$("grade-filter").value="all";$("status-filter").value="all";selectRow(row,true);
}
function download(name,content,type){
  const a=el("a");a.href=URL.createObjectURL(new Blob([content],{type}));a.download=name;document.body.append(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove();},1000);
}
function exportJSON(){download("k12set-i01-drafts.json",JSON.stringify({schema_version:1,status:"draft_unsigned",registry_sha256:data.registry_sha256,drafts},null,2)+"\n","application/json");$("export-status").textContent="Exported local draft packet. No approval has been recorded.";}
function csvCell(x){let s=String(x??"");if(/^[\t\r\n ]*[=+\-@]/.test(s))s="'"+s;return '"'+s.replaceAll('"','""')+'"';}
function exportCSV(){
  const headings=["target","revision","group","route","constituents","object_sha256","reviewer","boundary_case","counterexample","disposition","rationale","proposed_revision","signoff"];
  const rows=data.reviews.map(r=>{const d=drafts[r.id]||{};return [r.target,r.revision,r.group,r.route,r.constituents.map(c=>c.id).join(" "),r.object_sha256,d.reviewer,d.boundary_case,d.counterexample,d.disposition,d.rationale,d.proposed_revision,""];});
  download("k12set-i01-worksheet-draft.csv",[headings,...rows].map(r=>r.map(csvCell).join(",")).join("\r\n")+"\r\n","text/csv;charset=utf-8");$("export-status").textContent="Exported worksheet; signoff column is intentionally blank.";
}
function prepareIssue(){
  const message="Public I01 review draft packet (unsigned)\n\nRegistry SHA-256: "+data.registry_sha256+"\nDraft rows: "+Object.keys(drafts).length+" / "+data.reviews.length+"\n\nAttach the exported JSON or worksheet only if it contains public review material. Request agent validation, independent adjudication and revision proposals. This is not gate approval.";
  const url=REPO+"/issues/new?title="+encodeURIComponent("I01 review draft packet")+"&body="+encodeURIComponent(message);
  window.open(url,"_blank","noopener,noreferrer");$("export-status").textContent="GitHub issue prepared. Attach the exported file yourself if safe to publish; no draft text was sent.";
}
async function importDrafts(event){
  const f=event.target.files[0];if(!f)return;try{
    if(f.size>2_000_000)throw Error("File too large");
    const v=JSON.parse(await f.text());if(v.status!=="draft_unsigned"||v.schema_version!==1||v.registry_sha256!==data.registry_sha256)throw Error("Registry revision mismatch or non-draft file");
    const imported=validatedDrafts(v.drafts);let conflicts=0;for(const [id,d] of Object.entries(imported)){if(drafts[id]){conflicts++;continue;}drafts[id]=d;}
    persist();renderReviews();renderDetail();$("export-status").textContent="Imported "+(Object.keys(imported).length-conflicts)+" drafts; retained "+conflicts+" existing local drafts.";
  }catch(e){$("export-status").textContent="Import refused: "+e.message;}finally{event.target.value="";}
}
async function init(){
  try{
    const response=await fetch("data.json",{cache:"no-cache"});if(!response.ok)throw Error("Missing dashboard");
    data=await response.json();if(data.schema_version!==1||!Array.isArray(data.reviews)||!data.checkpoint)throw Error("Invalid dashboard");
    storageKey="k12set.review.drafts.v1."+data.registry_sha256;readDrafts();
    $("spec").textContent="SPECIFICATION "+data.checkpoint.spec_revision+" · OWNER CONSOLE";
    for(let g=0;g<=12;g++){const option=el("option","",g===0?"Kindergarten":"Grade "+g);option.value=g;$("grade-filter").append(option);}
    document.querySelectorAll(".tab").forEach(b=>b.addEventListener("click",()=>show(b.dataset.view)));
    $("refresh").addEventListener("click",refreshGitHub);["search","kind-filter","grade-filter","status-filter"].forEach(id=>$(id).addEventListener(id==="search"?"input":"change",renderReviews));
    $("review-form").addEventListener("submit",saveReview);$("clear-review").addEventListener("click",()=>{if(activeRow&&confirm("Remove this saved local draft?")){delete drafts[activeRow.id];persist();renderReviews();renderDetail();}});
    $("next-review").addEventListener("click",nextReview);$("export-json").addEventListener("click",exportJSON);$("export-csv").addEventListener("click",exportCSV);$("prepare-issue").addEventListener("click",prepareIssue);$("import-file").addEventListener("change",importDrafts);
    renderOverview();updateReviewProgress();$("workspace").classList.remove("hidden");refreshGitHub();
  }catch(error){$("load-error").classList.remove("hidden");$("connection").textContent="Unavailable";console.error(error);}
}
document.addEventListener("DOMContentLoaded",init);
