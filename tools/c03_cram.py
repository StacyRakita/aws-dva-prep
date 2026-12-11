#!/usr/bin/env python3
"""Add the Cram tab (topic cheat sheets, glossary, trigger table) to index.html. Idempotent.

Usage: python3 tools/c03_cram.py
Content lives in tools/cram_a.py, cram_b.py, cram_c.py (sheets) and cram_d.py (glossary, triggers).
"""
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
INDEX = os.path.join(os.path.dirname(HERE), "index.html")
GUIDE = os.path.join(os.path.dirname(HERE), "guide.html")

import cram_a  # noqa: E402
import cram_b  # noqa: E402,F401
import cram_c  # noqa: E402,F401
import cram_d  # noqa: E402

ORDER = ["exam", "limits", "iam", "cli-sdk", "ec2", "elb-asg", "vpc", "r53", "rds", "s3", "cloudfront",
         "lambda", "dynamodb", "apigw", "cognito", "stepfunctions", "messaging",
         "ecs", "beanstalk", "cfn", "sam", "cdk", "cicd", "patterns",
         "security", "iam-adv", "monitoring", "troubleshoot", "ai", "aidev", "presigned", "testing", "other"]
# which question / card topics belong to a sheet
QT = {"ec2": ["ec2", "storage"], "ecs": ["ecs", "containers"], "limits": ["limits"]}
DOM_ONLY = {"troubleshoot": "ts"}
CAT_ORDER = ["Start here", "Foundations", "Serverless", "Messaging", "Deploy and automate", "Security",
             "Monitor and fix", "AI and new in C03", "More services"]


def ser(d):
    return json.dumps(d, ensure_ascii=False).replace("</", "<\\/")


def load_D(src):
    m = re.search(r"var D = (\{.*?\});\n", src, re.S)
    assert m, "data line not found"
    D = json.loads(m.group(1))
    assert "var D = " + ser(D) + ";\n" == m.group(0), "serialization round trip differs"
    return D, m


def build_content(D):
    by = {t["id"]: t for t in cram_a.TOPICS}
    import cram_slides, cram_guide
    for mod in (cram_slides, cram_guide):
        for sid, extra in mod.ADD.items():
            by[sid]["key"] = by[sid]["key"] + [x for x in extra if x not in by[sid]["key"]]
    assert len(by) == len(cram_a.TOPICS), "duplicate sheet ids"
    missing = [i for i in ORDER if i not in by]
    extra = [i for i in by if i not in ORDER]
    assert not missing and not extra, (missing, extra)
    guide = open(GUIDE, encoding="utf-8").read()
    gids = set(re.findall(r'"id": "([a-z0-9-]+)", "label"', guide))
    sheets = []
    for i in ORDER:
        t = dict(by[i])
        assert t["cat"] in CAT_ORDER, t["cat"]
        t["qt"] = QT.get(i, [i])
        if i in DOM_ONLY:
            t["dom"] = DOM_ONLY[i]
        if i in gids:
            t["g"] = i
        for tb in t["tables"]:
            for row in tb["r"]:
                assert len(row) == len(tb["h"]), (i, tb["t"], row)
        sheets.append(t)
    gloss = []
    seen = set()
    for line in cram_d.GLOSSARY_RAW.strip().splitlines():
        p = [x.strip() for x in line.split(" | ")]
        assert len(p) == 4, line
        assert p[0] not in seen, "duplicate term " + p[0]
        assert p[3] in D["TOPICS"] or p[3] in {"patterns", "troubleshoot"}, line
        seen.add(p[0])
        gloss.append(p)
    trig = [list(x) for x in cram_d.TRIGGERS]
    for x in trig:
        assert len(x) == 3
    return sheets, gloss, trig


CARD_BASE = 7200000000

CSS = """
/*CRAM:css*/
.seg{display:flex;gap:6px;margin:10px 0 2px}.seg button{flex:1;border:1px solid var(--border);background:var(--surface2);border-radius:10px;padding:9px 4px;font:600 12px 'JetBrains Mono';color:var(--muted)}
.seg button.on{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.crq{width:100%;padding:11px 12px;border:1px solid var(--border);border-radius:11px;background:var(--surface);color:var(--text);font:inherit}
.crcat{font:600 10.5px 'JetBrains Mono';text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin:16px 4px 6px}
.crb{margin:0;padding-left:18px}.crb li{margin:5px 0}.crb code,.crt code,.trg code,.gl code{background:var(--surface2);border-radius:5px;padding:1px 5px;font-size:12.5px}
.crex{background:var(--surface2);border-radius:10px;padding:10px 12px;font-size:13.5px}.crex ul{margin:4px 0 0;padding-left:18px}
.crtrap{background:var(--trap,#fdf1dc);border:1px solid var(--trap-b,#e8c98b);border-radius:10px;padding:10px 12px;font-size:13.5px;margin-top:10px}.crtrap b.h{color:var(--accent)}
.crt{overflow-x:auto;margin:12px 0}.crt table{border-collapse:collapse;width:100%;font-size:13px}.crt th{text-align:left;font:600 10.5px 'JetBrains Mono';text-transform:uppercase;color:var(--muted);padding:6px 8px;border-bottom:2px solid var(--border)}
.crt td{padding:6px 8px;border-bottom:1px solid var(--border);vertical-align:top}.crt .cap{font:600 12px 'JetBrains Mono';margin-bottom:4px}
.gl,.trg{border-top:1px solid var(--border);padding:10px 2px;cursor:pointer}.gl:first-child,.trg:first-child{border-top:0}
.gl b.t{font-family:'JetBrains Mono',monospace;font-size:14px}.gl .uk{color:var(--muted);font-size:12.5px}.gl.k{opacity:.5}.gl .kk{float:right;font-size:12px;color:var(--ok)}
.trg .if{font-size:13.5px}.trg .th{margin-top:3px;font-weight:600}.trg .tp{font-size:12.5px;color:var(--muted)}.trg.hid .th,.trg.hid .tp{visibility:hidden}
.crdone{color:var(--ok);font-weight:700}
"""

JS = r"""
/*CRAM:js*/
var CR={v:"topics",q:"",open:null,hide:false,onlyNew:false};
function crLS(k,d){ try{ var x=JSON.parse(localStorage.getItem(k)); return x==null?d:x; }catch(e){ return d; } }
function crSet(k,v){ try{ localStorage.setItem(k,JSON.stringify(v)); }catch(e){} }
function crf(s){ return esc(s).replace(/\*\*(.+?)\*\*/g,"<b>$1</b>").replace(/`([^`]+)`/g,"<code>$1</code>").replace(/\*([^*]+)\*/g,"<i>$1</i>"); }
function crQs(sh){ var qt=sh.qt||[]; return QB.filter(function(q){ return sh.dom?q.d===sh.dom:qt.indexOf(q.t)>=0; }); }
function crCs(sh){ var qt=sh.qt||[]; return CB.filter(function(c){ return qt.indexOf(c.t)>=0; }); }
function crTab(tb){ return '<div class="crt"><div class="cap">'+crf(tb.t)+'</div><table><thead><tr>'+tb.h.map(function(x){ return '<th>'+crf(x)+'</th>'; }).join("")+'</tr></thead><tbody>'+tb.r.map(function(r){ return '<tr>'+r.map(function(c){ return '<td>'+crf(c)+'</td>'; }).join("")+'</tr>'; }).join("")+'</tbody></table></div>'; }
function crIdx(id){ for(var i=0;i<D.CRAM.sheets.length;i++) if(D.CRAM.sheets[i].id===id) return i; return -1; }
function renderCram(){
  if(CR.open) return renderSheet(CR.open);
  title("Cram"); chipStreak(); setBack(null);
  var done=crLS("cram_done",{}), nd=Object.keys(done).length, ns=D.CRAM.sheets.length;
  var h='<div class="card"><h2>Exam cram</h2><div class="muted">Short sheets per topic: what the exam asks, the facts, tables and traps. Then a glossary, and a list of keywords with the answer to think of.</div>';
  h+='<input class="crq" id="crq" type="search" placeholder="Search a term, service or fact" value="'+esc(CR.q)+'" autocomplete="off">';
  h+='<div class="seg"><button data-v="topics" class="'+(CR.v==="topics"?"on":"")+'">Topics</button><button data-v="gloss" class="'+(CR.v==="gloss"?"on":"")+'">Glossary</button><button data-v="trig" class="'+(CR.v==="trig"?"on":"")+'">If you see</button></div></div><div id="crbody"></div>';
  main.innerHTML=h;
  main.querySelectorAll(".seg button").forEach(function(b){ b.onclick=function(){ CR.v=b.dataset.v; CR.q=""; renderCram(); }; });
  var inp=$("#crq"); inp.oninput=function(){ CR.q=inp.value; crBody(); };
  crBody();
}
function crBody(){
  var el=$("#crbody"); if(!el) return; var q=(CR.q||"").trim().toLowerCase();
  if(q.length>1) el.innerHTML=crSearch(q);
  else el.innerHTML=CR.v==="topics"?crTopics():(CR.v==="gloss"?crGloss():crTrig());
  el.querySelectorAll("[data-open]").forEach(function(x){ x.onclick=function(){ CR.open=x.dataset.open; renderCram(); }; });
  el.querySelectorAll("[data-k]").forEach(function(x){ x.onclick=function(){ var k=crLS("cram_gk",{}); if(k[x.dataset.k]) delete k[x.dataset.k]; else k[x.dataset.k]=1; crSet("cram_gk",k); crBody(); }; });
  el.querySelectorAll(".trg").forEach(function(x){ x.onclick=function(){ x.classList.toggle("hid"); }; });
  var hb=$("#crhide"); if(hb) hb.onclick=function(){ CR.hide=!CR.hide; crBody(); };
  var nb=$("#crnew"); if(nb) nb.onclick=function(){ CR.onlyNew=!CR.onlyNew; crBody(); };
  var gd=$("#crgd"); if(gd) gd.onclick=function(){ var l=shuffle(CB.filter(function(c){ return c.t==="gloss"; })); l.sort(function(a,b){ return (S.c[a.id]?S.c[a.id].d:-1)-(S.c[b.id]?S.c[b.id].d:-1); }); startRun("Glossary",l.slice(0,20).map(function(c){ return {t:"c",id:c.id}; })); };
  var wk=el.querySelectorAll("[data-weak]"); wk.forEach(function(x){ x.onclick=function(){ CR.open=x.dataset.weak; renderCram(); }; });
}
function crTopics(){
  var done=crLS("cram_done",{}), nd=Object.keys(done).length, ns=D.CRAM.sheets.length, h="";
  h+='<div class="card"><div class="row" style="align-items:center;justify-content:space-between"><b>Read through</b><span class="tag">'+nd+' / '+ns+' reviewed</span></div><div class="muted" style="margin-top:4px">Open a sheet, read it, tap Mark reviewed. Quiz buttons are at the end of each sheet.</div>';
  var wt=weakTopics(), shown=0, wh="";
  D.CRAM.sheets.forEach(function(sh){ if(shown<4&&wt.some(function(t){ return (sh.qt||[]).indexOf(t)>=0; })){ shown++; wh+='<button class="item" data-weak="'+sh.id+'"><span>'+esc(sh.name)+'<small>Below 70% in your answers</small></span><span class="tag bad">weak</span></button>'; } });
  if(wh) h+='<div class="crcat" style="margin-top:12px">Start with your weak topics</div>'+wh;
  h+='</div>';
  D.CRAM.cats.forEach(function(cat){
    var items=D.CRAM.sheets.filter(function(s){ return s.cat===cat; }); if(!items.length) return;
    h+='<div class="crcat">'+esc(cat)+'</div><div class="card" style="padding:6px 14px">'+items.map(function(s){ var n=crQs(s).length; return '<button class="item" data-open="'+s.id+'"><span>'+esc(s.name)+'<small>'+(n?n+' questions':'reference')+'</small></span><span class="tag '+(done[s.id]?"ok":"")+'">'+(done[s.id]?"read":"open")+'</span></button>'; }).join("")+'</div>';
  });
  return h;
}
function crGloss(){
  var k=crLS("cram_gk",{}), G=D.CRAM.gloss, nk=G.filter(function(g){ return k[g[0]]; }).length;
  var h='<div class="card"><div class="row" style="align-items:center;justify-content:space-between"><b>'+G.length+' terms</b><span class="tag">'+nk+' known</span></div><div class="muted" style="margin:4px 0 10px">Tap a term to mark it as known (it fades). Use the drill for spaced repetition.</div><div class="row"><button class="btn primary grow" id="crgd">Drill glossary cards</button><button class="btn grow" id="crnew">'+(CR.onlyNew?"Show all":"Hide known")+'</button></div></div><div class="card" style="padding:6px 14px">';
  h+=G.filter(function(g){ return !(CR.onlyNew&&k[g[0]]); }).map(function(g){ return '<div class="gl'+(k[g[0]]?" k":"")+'" data-k="'+esc(g[0])+'">'+(k[g[0]]?'<span class="kk">known</span>':'')+'<b class="t">'+esc(g[0])+'</b><div>'+crf(g[1])+'</div><div class="uk">'+esc(g[2])+'</div></div>'; }).join("");
  return h+'</div>';
}
function crTrig(){
  var h='<div class="card"><div class="row" style="align-items:center;justify-content:space-between"><b>If the question says...</b><button class="btn small" id="crhide">'+(CR.hide?"Show answers":"Hide answers")+'</button></div><div class="muted" style="margin-top:4px">Cover the answer, say it aloud, then tap the row to check. This is the pattern the exam repeats.</div></div><div class="card" style="padding:6px 14px">';
  h+=D.CRAM.trig.map(function(t){ return '<div class="trg'+(CR.hide?" hid":"")+'"><div class="if">'+crf(t[0])+'</div><div class="th">&rarr; '+crf(t[1])+'</div>'+(t[2]?'<div class="tp">'+crf(t[2])+'</div>':'')+'</div>'; }).join("");
  return h+'</div>';
}
function crSearch(q){
  var out="", n=0;
  D.CRAM.gloss.forEach(function(g){ if(n<60&&(g[0]+" "+g[1]+" "+g[2]).toLowerCase().indexOf(q)>=0){ n++; out+='<div class="gl"><b class="t">'+esc(g[0])+'</b> <span class="muted">glossary</span><div>'+crf(g[1])+'</div><div class="uk">'+esc(g[2])+'</div></div>'; } });
  D.CRAM.trig.forEach(function(t){ if(n<60&&t.join(" ").toLowerCase().indexOf(q)>=0){ n++; out+='<div class="trg"><div class="if">'+crf(t[0])+'</div><div class="th">&rarr; '+crf(t[1])+'</div></div>'; } });
  D.CRAM.sheets.forEach(function(sh){
    var hits=[]; sh.key.concat(sh.traps||[]).forEach(function(b){ if(b.toLowerCase().indexOf(q)>=0) hits.push(b); });
    sh.tables.forEach(function(tb){ tb.r.forEach(function(r){ var s=r.join(" | "); if(s.toLowerCase().indexOf(q)>=0) hits.push(s); }); });
    if(sh.name.toLowerCase().indexOf(q)>=0&&!hits.length) hits.push("Open the sheet");
    if(hits.length&&n<60){ n++; out+='<div class="card" data-open="'+sh.id+'" style="cursor:pointer"><b>'+esc(sh.name)+'</b><ul class="crb">'+hits.slice(0,3).map(function(b){ return '<li>'+crf(b)+'</li>'; }).join("")+'</ul></div>'; }
  });
  return out||'<div class="card"><div class="muted">Nothing found. Try another word.</div></div>';
}
function renderSheet(id){
  var i=crIdx(id), sh=D.CRAM.sheets[i]; if(!sh){ CR.open=null; return renderCram(); }
  title(sh.name); chipStreak(); window.scrollTo(0,0);
  setBack(function(){ CR.open=null; renderCram(); });
  var done=crLS("cram_done",{}), qs=crQs(sh), cs=crCs(sh);
  var h='<div class="card"><div class="eyebrow">'+esc(sh.cat)+'</div><h2>'+esc(sh.name)+'</h2>';
  h+='<div class="crex"><b>What the exam asks</b><ul>'+sh.exam.map(function(x){ return '<li>'+crf(x)+'</li>'; }).join("")+'</ul></div>';
  h+='<h3 style="margin-top:14px">Know this</h3><ul class="crb">'+sh.key.map(function(x){ return '<li>'+crf(x)+'</li>'; }).join("")+'</ul>';
  h+=sh.tables.map(crTab).join("");
  if(sh.traps&&sh.traps.length) h+='<div class="crtrap"><b class="h">Traps</b><ul class="crb">'+sh.traps.map(function(x){ return '<li>'+crf(x)+'</li>'; }).join("")+'</ul></div>';
  h+='</div><div class="card"><div class="row">';
  if(qs.length) h+='<button class="btn primary grow" id="shq">Quiz this topic ('+qs.length+')</button>';
  if(cs.length) h+='<button class="btn grow" id="shc">Cards ('+cs.length+')</button>';
  h+='</div><button class="btn block" id="shd" style="margin-top:8px">'+(done[sh.id]?"Reviewed. Tap to undo":"Mark reviewed")+'</button>';
  if(sh.g) h+='<a class="btn block" style="margin-top:8px;text-align:center" href="guide.html?from=app&v='+VQ+'#'+esc(sh.g)+'">Full notes (long version)</a>';
  h+='<div class="row" style="margin-top:8px">'+(i>0?'<button class="btn small grow" id="shp">&larr; '+esc(D.CRAM.sheets[i-1].name)+'</button>':'')+(i<D.CRAM.sheets.length-1?'<button class="btn small grow" id="shn">'+esc(D.CRAM.sheets[i+1].name)+' &rarr;</button>':'')+'</div></div>';
  main.innerHTML=h;
  var q=$("#shq"); if(q) q.onclick=function(){ practiceSet(sh.name,function(x){ return sh.dom?x.d===sh.dom:(sh.qt||[]).indexOf(x.t)>=0; }); };
  var c=$("#shc"); if(c) c.onclick=function(){ var l=shuffle(cs).slice(0,20); startRun(sh.name,l.map(function(x){ return {t:"c",id:x.id}; })); };
  $("#shd").onclick=function(){ var d=crLS("cram_done",{}); if(d[sh.id]) delete d[sh.id]; else d[sh.id]=1; crSet("cram_done",d); renderSheet(id); };
  var p=$("#shp"); if(p) p.onclick=function(){ CR.open=D.CRAM.sheets[i-1].id; renderCram(); };
  var nx=$("#shn"); if(nx) nx.onclick=function(){ CR.open=D.CRAM.sheets[i+1].id; renderCram(); };
}
/*CRAM:end*/
"""

NAV = ('<button data-tab="cram"><svg viewBox="0 0 24 24"><path d="M5 4h14v16H5z"/><path d="M8 9h8M8 13h8M8 17h5"/></svg>Cram</button>')


def main():
    src = open(INDEX, encoding="utf-8").read()
    D, m = load_D(src)
    sheets, gloss, trig = build_content(D)
    D["CRAM"] = {"sheets": sheets, "cats": CAT_ORDER, "gloss": gloss, "trig": trig}
    D["TOPICS"]["gloss"] = "Glossary (terms and acronyms)"
    D["C"] = [c for c in D["C"] if not (CARD_BASE <= c["id"] < CARD_BASE + 100000)]
    ids = {c["id"] for c in D["C"]}
    for n, g in enumerate(gloss):
        cid = CARD_BASE + n + 1
        assert cid not in ids
        D["C"].append({"id": cid, "t": "gloss", "f": g[0] + ": what is it?", "b": g[1] + " (" + g[2] + ")"})
    src = src[:m.start()] + "var D = " + ser(D) + ";\n" + src[m.end():]

    # css
    src = re.sub(r"\n/\*CRAM:css\*/.*?(?=</style>)", "\n", src, flags=re.S)
    src = src.replace("</style>", CSS + "</style>", 1)
    # js: put before the runner section marker (functions are hoisted, order does not matter)
    if "/*CRAM:js*/" in src:
        src = re.sub(r"\n/\*CRAM:js\*/.*?/\*CRAM:end\*/\n", "\n", src, flags=re.S)
    anchor = "// ---------- runner"
    assert anchor in src
    src = src.replace(anchor, JS + "\n" + anchor, 1)
    # route
    if "cram:renderCram" not in src:
        old = "progress:renderProgress})[t]();"
        assert old in src
        src = src.replace(old, "progress:renderProgress,cram:renderCram})[t]();", 1)
    if "CR.open=null;tab=t" not in src:
        old = "function go(t){ if(!leave()) return; run=null; setBack(null); tab=t;"
        assert old in src
        src = src.replace(old, "function go(t){ if(!leave()) return; run=null; setBack(null); if(t===\"cram\"&&tab===\"cram\") CR.open=null;tab=t;", 1)
    # nav button (after Cards)
    if 'data-tab="cram"' not in src:
        mm = re.search(r'<button data-tab="cards">.*?</button>', src, re.S)
        assert mm
        src = src[:mm.end()] + "\n" + NAV + src[mm.end():]
    # shorten nav labels a bit so six tabs fit
    # build number
    new = str(int(time.time()))
    src, nsub = re.subn(r'BUILD="\d+"', 'BUILD="%s"' % new, src)
    assert nsub >= 1
    open(INDEX, "w", encoding="utf-8").write(src)
    print("sheets", len(sheets), "glossary", len(gloss), "triggers", len(trig), "cards", len(D["C"]), "BUILD", new)


if __name__ == "__main__":
    main()
