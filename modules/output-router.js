/* EasyReach Universal Output Router — Stage 2
 * Adds output-format selection and workflow routing to the existing local workstation.
 * This module plans and records requested deliverables; it does not generate files or
 * connect to external platforms. Those capabilities are separate implementation stages.
 */
(() => {
  "use strict";
  const STORAGE_KEY = "easyreach-workstation-v1";
  const FORMATS = [
    { id:"DOCX", name:"Word document", ext:".docx", desc:"Editable Microsoft Word document", group:"documents" },
    { id:"PDF", name:"PDF document", ext:".pdf", desc:"Formatted final document", group:"documents" },
    { id:"PPTX", name:"PowerPoint", ext:".pptx", desc:"Editable slide presentation", group:"presentations" },
    { id:"XLSX", name:"Excel workbook", ext:".xlsx", desc:"Spreadsheet with formulas where required", group:"data" },
    { id:"ZIP", name:"ZIP package", ext:".zip", desc:"Package the requested final deliverables", group:"package" },
    { id:"FIGMA", name:"Figma prototype", ext:"Figma link", desc:"Editable design and clickable prototype", group:"interactive" },
    { id:"GENIALLY", name:"Genially presentation", ext:"Genially link", desc:"Interactive presentation, if connected", group:"interactive" },
    { id:"WEBSITE", name:"Website", ext:"Website URL", desc:"Published website, if supported", group:"interactive" }
  ];
  const ROUTES = {
    DOCX:"Create an editable Word document. Inspect the actual DOCX before delivery.",
    PDF:"Create a formatted PDF. Inspect rendered pages before delivery.",
    PPTX:"Create an editable PowerPoint deck. Inspect slides and verify links/animations where requested.",
    XLSX:"Create an actual Excel workbook. Verify formulas, references, validation, and formatting.",
    ZIP:"Package only the approved final deliverables and include a manifest.",
    FIGMA:"Create an editable Figma file and clickable prototype using an authorized Figma integration.",
    GENIALLY:"Create a Genially interactive presentation using an authorized Genially integration.",
    WEBSITE:"Create and publish a website using an authorized website platform and deployment workflow."
  };
  const esc = value => String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const readDB = () => {
    try { const value = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"); return value && Array.isArray(value.projects) ? value : {projects:[]}; }
    catch (_) { return {projects:[]}; }
  };
  const writeDB = db => localStorage.setItem(STORAGE_KEY, JSON.stringify(db));
  const inferFormats = project => {
    const text = [project?.format, project?.deliverables].filter(Boolean).join(" ").toLowerCase();
    const found = [];
    if (/\\b(word|docx|microsoft word)\\b/.test(text)) found.push("DOCX");
    if (/\\b(pdf)\\b/.test(text)) found.push("PDF");
    if (/\\b(pptx|powerpoint|power point|slide deck|slides|presentation)\\b/.test(text)) found.push("PPTX");
    if (/\\b(xlsx|excel|spreadsheet|workbook)\\b/.test(text)) found.push("XLSX");
    if (/\\b(zip|compressed package)\\b/.test(text)) found.push("ZIP");
    if (/\\b(figma|prototype)\\b/.test(text)) found.push("FIGMA");
    if (/\\b(genially)\\b/.test(text)) found.push("GENIALLY");
    if (/\\b(website|web site|webpage|web page)\\b/.test(text)) found.push("WEBSITE");
    return [...new Set(found)];
  };
  const routePlan = formats => {
    const selected = FORMATS.filter(item => formats.includes(item.id));
    const steps = [];
    if (formats.includes("DOCX")) steps.push("Generate and inspect the editable DOCX source.");
    if (formats.includes("PDF")) steps.push(formats.includes("DOCX") ? "Export the approved DOCX content to PDF, then inspect every rendered page." : "Create the PDF from the approved source content, then inspect every rendered page.");
    if (formats.includes("PPTX")) steps.push("Generate a separate editable PPTX deck and inspect every slide.");
    if (formats.includes("XLSX")) steps.push("Generate the XLSX workbook and verify formulas, data validation, and displayed values.");
    if (formats.includes("FIGMA")) steps.push("Create the Figma design/prototype separately; verify the actual file and prototype links.");
    if (formats.includes("GENIALLY")) steps.push("Create the Genially project separately; verify its share link and interactive elements.");
    if (formats.includes("WEBSITE")) steps.push("Build and publish the website separately; verify the live URL and responsive behavior.");
    if (formats.includes("ZIP")) steps.push("After all requested files pass QA, package only approved final files into a ZIP with a manifest.");
    return { selected: selected.map(x=>x.id), steps, notes:[
      formats.includes("PPTX") && (formats.includes("FIGMA") || formats.includes("GENIALLY") || formats.includes("WEBSITE")) ? "PowerPoint and website-style/interactive outputs are separate deliverables. Do not claim prototype interactions were preserved in PPTX." : null,
      formats.includes("FIGMA") ? "Figma creation requires a working authorized Figma integration; a prompt or design specification alone is not a Figma file." : null,
      formats.includes("GENIALLY") ? "Genially creation requires a working authorized Genially integration." : null,
      formats.includes("WEBSITE") ? "Publishing requires an authorized platform and appropriate hosting/deployment permissions." : null,
      formats.includes("ZIP") ? "ZIP packaging happens after the other selected deliverables are generated and inspected." : null
    ].filter(Boolean), status:"planned" };
  };
  const root = document.querySelector(".content");
  const nav = document.querySelector(".sidebar .nav");
  if (!root || !nav || document.getElementById("view-outputs")) return;
  const navButton = document.createElement("button");
  navButton.type = "button";
  navButton.dataset.view = "outputs";
  navButton.innerHTML = '<span class="ico">⇄</span>Output Router';
  nav.appendChild(navButton);
  const section = document.createElement("section");
  section.className = "view";
  section.id = "view-outputs";
  section.innerHTML = `
    <div class="pagehead"><div><div class="eyebrow">Deliverable planning</div><h1>Universal Output Router</h1><p>Select exactly what the project must produce. The router records the requested formats and prepares the correct production sequence.</p></div></div>
    <div class="notice">This first-stage router selects and plans workflows. It does not itself generate DOCX, PDF, PPTX, XLSX, Figma, Genially, or website deliverables. Those require their dedicated production engines and authorized integrations.</div>
    <div class="card" style="margin-bottom:16px">
      <div class="formgrid">
        <div class="field full"><label for="orProject">Existing project</label><select id="orProject"><option value="">Choose a project</option></select><span class="hint">Project format suggestions are inferred from its current format and deliverables fields. Confirm them below.</span></div>
        <div class="field"><label for="orName">Project output label</label><input id="orName" placeholder="e.g. Company Profile"></div>
        <div class="field"><label for="orService">Primary service</label><select id="orService"><option value="">Use project service</option><option>Business Documentation</option><option>Customer Experience Materials</option><option>Business Operations Manual</option><option>Company Profile</option><option>Business Plan</option><option>Other / To be clarified</option></select></div>
      </div>
    </div>
    <div class="card">
      <div class="section-title"><h2>Requested output formats</h2><span class="pill">Multi-select</span></div>
      <div id="orFormats" class="grid" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px">
        ${FORMATS.map(f=>`<label class="step" style="cursor:pointer;align-items:flex-start"><input type="checkbox" value="${f.id}" data-or-format style="margin-top:4px"><span><strong>${f.name} (${f.ext})</strong><small>${f.desc}</small></span></label>`).join("")}
      </div>
      <div class="toolbar" style="margin-top:16px"><button class="btn" id="orClear" type="button">Clear selection</button><button class="btn" id="orInfer" type="button">Suggest from project brief</button><button class="btn primary" id="orSave" type="button">Save output plan</button></div>
    </div>
    <div class="grid two" style="margin-top:16px">
      <div class="card"><div class="section-title"><h2>Production sequence</h2><span class="pill" id="orCount">0 selected</span></div><div id="orSequence" class="steps"><div class="empty">Select one or more output formats.</div></div></div>
      <div class="card"><div class="section-title"><h2>Routing limitations</h2></div><div id="orNotes" class="muted" style="font-size:12px">No output selected.</div><div class="divider"></div><p class="hint">Approval rule: the router does not approve scope, authorize extra deliverables, publish client work, or bypass the existing project-stage approval gates.</p></div>
    </div>
    <div class="card" style="margin-top:16px"><div class="section-title"><h2>Router logic self-test</h2><button class="btn" id="orTest" type="button">Run routing tests</button></div><div id="orTests" class="muted" style="font-size:12px">Tests verify format-to-workflow selection only, not file generation or external integrations.</div></div>`;
  root.appendChild(section);

  const projectSelect = section.querySelector("#orProject");
  const selectedFormats = () => [...section.querySelectorAll("[data-or-format]:checked")].map(el=>el.value);
  const setFormats = formats => section.querySelectorAll("[data-or-format]").forEach(el=>{el.checked=formats.includes(el.value);});
  const refreshProjects = () => {
    const db=readDB(), prior=projectSelect.value;
    projectSelect.innerHTML='<option value="">Choose a project</option>'+db.projects.map(p=>'<option value="'+esc(p.id)+'">'+esc(p.id)+' — '+esc(p.client||"Unnamed client")+'</option>').join("");
    if(db.projects.some(p=>p.id===prior)) projectSelect.value=prior;
  };
  const showPlan = () => {
    const formats=selectedFormats(), plan=routePlan(formats);
    section.querySelector("#orCount").textContent=formats.length+" selected";
    section.querySelector("#orSequence").innerHTML=plan.steps.length?plan.steps.map((step,i)=>'<div class="step"><div class="stepnum">'+(i+1)+'</div><div><strong>'+esc(step)+'</strong></div></div>').join(""):'<div class="empty">Select one or more output formats.</div>';
    section.querySelector("#orNotes").innerHTML=plan.notes.length?plan.notes.map(note=>'<p>• '+esc(note)+'</p>').join(""):'<p>No special integration notes for this selection.</p>';
  };
  const loadProject = () => {
    const p=readDB().projects.find(item=>item.id===projectSelect.value);
    if(!p) return;
    section.querySelector("#orName").value=p.outputLabel||p.client||p.service||"";
    section.querySelector("#orService").value=p.service||"";
    const formats=Array.isArray(p.outputFormats)&&p.outputFormats.length?p.outputFormats:inferFormats(p);
    setFormats(formats); showPlan();
  };
  const showView = () => {
    document.querySelectorAll(".view").forEach(el=>el.classList.remove("active"));
    section.classList.add("active");
    document.querySelectorAll(".nav button").forEach(el=>el.classList.toggle("active",el===navButton));
    const crumb=document.getElementById("crumb"); if(crumb) crumb.textContent="Output Router";
    const sidebar=document.getElementById("sidebar"); if(sidebar) sidebar.classList.remove("open");
    refreshProjects();
  };
  navButton.addEventListener("click",showView);
  section.querySelectorAll("[data-or-format]").forEach(el=>el.addEventListener("change",showPlan));
  projectSelect.addEventListener("change",loadProject);
  section.querySelector("#orClear").addEventListener("click",()=>{setFormats([]);showPlan();});
  section.querySelector("#orInfer").addEventListener("click",()=>{const p=readDB().projects.find(item=>item.id===projectSelect.value);if(!p){alert("Choose an existing project first.");return;}setFormats(inferFormats(p));showPlan();});
  section.querySelector("#orSave").addEventListener("click",()=>{
    const formats=selectedFormats();
    if(!formats.length){alert("Select at least one output format.");return;}
    const db=readDB(),p=db.projects.find(item=>item.id===projectSelect.value);
    if(!p){alert("Choose an existing project. Create it in Client Analyzer first.");return;}
    p.outputLabel=section.querySelector("#orName").value.trim();
    p.outputFormats=formats;
    p.outputPlan=routePlan(formats);
    p.outputPlan.savedAt=new Date().toISOString();
    p.outputPlan.status="planned";
    writeDB(db);
    alert("Output plan saved to this browser's project record. No files have been generated.");
  });
  section.querySelector("#orTest").addEventListener("click",()=>{
    const cases=[
      {name:"Company Profile — DOCX + PDF",input:["DOCX","PDF"],expected:["DOCX","PDF"]},
      {name:"Business Plan — PDF only",input:["PDF"],expected:["PDF"]},
      {name:"Business Proposal — DOCX + PPTX",input:["DOCX","PPTX"],expected:["DOCX","PPTX"]},
      {name:"Operations Manual — DOCX + PDF + ZIP",input:["DOCX","PDF","ZIP"],expected:["DOCX","PDF","ZIP"]},
      {name:"Company Profile — PPTX + Figma",input:["PPTX","FIGMA"],expected:["PPTX","FIGMA"]}
    ];
    const results=cases.map(c=>{const actual=routePlan(c.input).selected;return {...c,pass:JSON.stringify(actual)===JSON.stringify(c.expected)};});
    section.querySelector("#orTests").innerHTML=results.map(r=>'<p><b style="color:'+(r.pass?'#14845b':'#bd3c4a')+'">'+(r.pass?'PASS':'FAIL')+'</b> — '+esc(r.name)+' <span class="hint">('+esc(r.input.join(" + "))+')</span></p>').join("")+'<p><b>'+results.filter(r=>r.pass).length+'/'+results.length+' routing tests passed.</b> These are routing tests, not production-engine tests.</p>';
  });
  refreshProjects();
  showPlan();
  window.EasyReachOutputRouter = { inferFormats, routePlan, formats:FORMATS.map(f=>f.id) };
})();
