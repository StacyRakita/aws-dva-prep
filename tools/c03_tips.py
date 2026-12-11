#!/usr/bin/env python3
"""Generate tips.js (inline term hints) and wire it into guide.html and index.html. Idempotent.

Usage: python3 tools/c03_tips.py   (run after c03_cram.py, it reuses the BUILD number of index.html)
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import tips_data  # noqa: E402

LOGIC = r"""
(function(){
  var T=window.TIPS, MAP={}, terms=[];
  T.forEach(function(t){ MAP[t[0].toLowerCase()]={t:t[0],en:t[1],uk:t[2],cs:/[A-Z]/.test(t[0])}; terms.push(t[0]); });
  terms.sort(function(a,b){ return b.length-a.length; });
  var esc=function(s){ return s.replace(/[.*+?^${}()|[\]\\\/]/g,"\\$&"); };
  var RE=new RegExp("(^|[^A-Za-z0-9])("+terms.map(esc).join("|")+")(?![A-Za-z0-9])","gi");
  var SKIP={CODE:1,PRE:1,A:1,BUTTON:1,SCRIPT:1,STYLE:1,INPUT:1,TEXTAREA:1,SELECT:1,svg:1,SVG:1};
  var BLOCK=/^(LI|P|TD|TH|DIV|H1|H2|H3|H4|H5|H6|SUMMARY|LABEL)$/;
  function block(n){ while(n&&n.parentNode){ n=n.parentNode; if(n.nodeType===1&&BLOCK.test(n.tagName)) return n; } return null; }
  function skip(n){ while(n){ if(n.nodeType===1&&(SKIP[n.tagName]||(n.classList&&(n.classList.contains("tip")||n.classList.contains("notip"))))) return true; n=n.parentNode; } return false; }
  function run(scope){
    if(scope.getAttribute("data-tp")) return; scope.setAttribute("data-tp","1");
    var w=document.createTreeWalker(scope,NodeFilter.SHOW_TEXT,null,false), nodes=[], n;
    while((n=w.nextNode())){ if(n.nodeValue.length>1&&!skip(n.parentNode)) nodes.push(n); }
    var seen=new WeakMap(), sc={};
    nodes.forEach(function(tn){
      var s=tn.nodeValue, out=null, last=0, m, b=block(tn), set=seen.get(b)||{}; if(b) seen.set(b,set);
      RE.lastIndex=0;
      while((m=RE.exec(s))){
        var txt=m[2], e=MAP[txt.toLowerCase()]; if(!e) continue;
        if(e.cs&&txt!==e.t) continue;
        var key=e.t.toLowerCase(); if(set[key]||(!e.cs&&sc[key])) continue; set[key]=1; sc[key]=1;
        var at=m.index+m[1].length;
        out=out||document.createDocumentFragment();
        out.appendChild(document.createTextNode(s.slice(last,at)));
        var sp=document.createElement("span"); sp.className="tip"; sp.setAttribute("data-tk",key); sp.textContent=txt; sp.title=e.t+": "+e.en;
        out.appendChild(sp); last=at+txt.length;
      }
      if(out){ out.appendChild(document.createTextNode(s.slice(last))); tn.parentNode.replaceChild(out,tn); }
    });
  }
  function all(){ document.querySelectorAll(".tipscope,article.topic").forEach(run); }
  var box=null, timer=null;
  function hide(){ if(box){ box.style.display="none"; } }
  function show(sp){
    var e=MAP[sp.getAttribute("data-tk")]; if(!e) return;
    if(!box){ box=document.createElement("div"); box.id="tipbox"; box.className="notip"; document.body.appendChild(box); }
    box.innerHTML="<b></b><div class='en'></div><div class='uk'></div>";
    box.firstChild.textContent=e.t; box.childNodes[1].textContent=e.en; box.childNodes[2].textContent=e.uk;
    box.style.display="block"; clearTimeout(timer); timer=setTimeout(hide,9000);
  }
  document.addEventListener("click",function(ev){ var t=ev.target; if(t&&t.classList&&t.classList.contains("tip")){ ev.preventDefault(); ev.stopPropagation(); show(t); } else if(box&&!(box.contains&&box.contains(t))) hide(); },true);
  var st=document.createElement("style");
  st.textContent=".tip{border-bottom:1.5px dotted var(--accent,#b3620a);cursor:help}#tipbox{display:none;position:fixed;left:50%;transform:translateX(-50%);bottom:calc(88px + env(safe-area-inset-bottom,0px));width:min(92vw,520px);z-index:200;background:var(--surface,#fff);color:var(--text,#1b2028);border:1px solid var(--accent,#b3620a);border-radius:12px;padding:10px 14px;box-shadow:0 8px 28px rgba(0,0,0,.25);font:14px/1.45 Inter,system-ui,sans-serif}#tipbox b{font-family:'JetBrains Mono',monospace;color:var(--accent,#b3620a)}#tipbox .uk{color:var(--muted,#66707c);margin-top:3px}";
  document.head.appendChild(st);
  var pend=null; new MutationObserver(function(){ clearTimeout(pend); pend=setTimeout(all,120); }).observe(document.documentElement,{childList:true,subtree:true});
  if(document.readyState!=="loading") all(); else document.addEventListener("DOMContentLoaded",all);
})();
"""


def main():
    tips = []
    seen = set()
    for line in tips_data.RAW.strip().splitlines():
        p = [x.strip() for x in line.split(" | ")]
        assert len(p) == 3, line
        assert p[0] not in seen, "duplicate " + p[0]
        seen.add(p[0])
        tips.append(p)
    open(os.path.join(ROOT, "tips.js"), "w", encoding="utf-8").write(
        "window.TIPS=" + json.dumps(tips, ensure_ascii=False) + ";" + LOGIC)
    idx = os.path.join(ROOT, "index.html")
    import time
    build = str(int(time.time()))
    t = open(idx, encoding="utf-8").read()
    t, n = re.subn(r'BUILD="\d+"', 'BUILD="%s"' % build, t)
    assert n >= 1
    open(idx, "w", encoding="utf-8").write(t)
    tag = '<script src="tips.js?v=%s"></script>' % build
    for name in ("index.html", "guide.html"):
        path = os.path.join(ROOT, name)
        s = open(path, encoding="utf-8").read()
        s = re.sub(r'<script src="tips\.js\?v=\d+"></script>', "", s)
        assert "</body>" in s
        s = s.replace("</body>", tag + "</body>", 1)
        if name == "index.html":
            old = "main.innerHTML=h;\n  var q=$(\"#shq\")"
            if "tipscope" not in s:
                assert old in s
                s = s.replace(old, "main.innerHTML='<div class=\"tipscope\">'+h+'</div>';\n  var q=$(\"#shq\")", 1)
        open(path, "w", encoding="utf-8").write(s)
    print("tips", len(tips), "build", build)


if __name__ == "__main__":
    main()
