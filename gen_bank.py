# -*- coding: utf-8 -*-
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bank_tf import TF, MCQ
from bank_calc import CALC, EX

LEC_NAMES = {
    1: "م1", 2: "م2", 3: "م3", 4: "م4", 5: "م5",
    6: "م6", 7: "م7", 8: "م8", 9: "م9", 10: "م10",
}

items = []
for n, q, ans, lec, why, src in TF:
    items.append({
        "k": "tf%d" % n, "sec": "tf", "n": n, "lec": lec, "q": q,
        "opts": None, "ans": 1 if ans else 0,
        "ansTxt": "صح" if ans else "خطأ",
        "src": src, "steps": [why], "given": None,
    })
for n, q, opts, ai, lec, steps, note, src in MCQ:
    items.append({
        "k": "mcq%d" % n, "sec": "mcq", "n": n, "lec": lec, "q": q,
        "opts": opts, "ans": ai,
        "ansTxt": "(%s) %s" % (["أ", "ب", "ج", "د"][ai], opts[ai]),
        "src": src, "steps": steps + ([note] if note else []), "given": None,
    })
for n, q, given, ansTxt, lec, steps in CALC:
    items.append({
        "k": "calc%d" % n, "sec": "calc", "n": n, "lec": lec, "q": q,
        "opts": None, "ans": None, "ansTxt": ansTxt,
        "src": "calc", "steps": steps, "given": given,
    })
for n, q, given, ansTxt, lec, steps in EX:
    items.append({
        "k": "ex%d" % n, "sec": "ex", "n": n, "lec": lec, "q": q,
        "opts": None, "ans": None, "ansTxt": ansTxt,
        "src": "file", "steps": steps, "given": given,
    })

counts = {"tf": 0, "mcq": 0, "calc": 0, "ex": 0}
lec_counts = {}
for it in items:
    counts[it["sec"]] += 1
    lec_counts[it["lec"]] = lec_counts.get(it["lec"], 0) + 1
total = len(items)

DATA = json.dumps(items, ensure_ascii=False)

CSS = """
:root{--bg:#f1f5f9;--card:#fff;--txt:#1e293b;--muted:#64748b;--pri:#2563eb;--prisoft:#dbeafe;--ok:#16a34a;--okbg:#dcfce7;--bad:#dc2626;--badbg:#fee2e2;--line:#e2e8f0;--head:#fff;--warn:#b45309;--warnbg:#fef3c7;}
[data-theme="dark"]{--bg:#0f172a;--card:#1e293b;--txt:#e2e8f0;--muted:#94a3b8;--pri:#3b82f6;--prisoft:#1e3a8a;--ok:#22c55e;--okbg:#14532d;--bad:#f87171;--badbg:#450a0a;--line:#334155;--head:#1e293b;--warn:#fbbf24;--warnbg:#422006;}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--txt);font-family:"Cairo",Tahoma,sans-serif;line-height:1.9}
.topbar{position:sticky;top:0;z-index:30;display:flex;align-items:center;gap:10px;padding:10px 14px;background:var(--head);border-bottom:1px solid var(--line)}
.brand{font-weight:800;font-size:15px;flex:1}
.ibtn{border:1px solid var(--line);background:var(--card);color:var(--txt);border-radius:10px;padding:7px 11px;cursor:pointer;font-family:inherit;font-size:14px;text-decoration:none;display:inline-flex;align-items:center;gap:6px}
.wrap{max-width:920px;margin:0 auto;padding:14px 14px 80px}
h1{font-size:20px;margin:14px 0 6px}
.lead{color:var(--muted);font-size:14px;margin:0 0 14px}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:12px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 6px;text-align:center}
.tile b{display:block;font-size:20px}
.tile span{font-size:11.5px;color:var(--muted)}
.tile.a b{color:var(--pri)} .tile.b b{color:var(--ok)} .tile.c b{color:var(--warn)}
.legend{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 14px;margin-bottom:12px;font-size:13px}
.legend b{color:var(--pri)}
.seg{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 10px}
.seg button{border:1px solid var(--line);background:var(--card);color:var(--txt);border-radius:12px;padding:8px 14px;font-family:inherit;font-size:14px;cursor:pointer;font-weight:700}
.seg button.on{background:var(--pri);color:#fff;border-color:var(--pri)}
.seg button span{font-weight:400;opacity:.85;font-size:12.5px;margin-inline-start:5px}
.chips{display:flex;flex-wrap:wrap;gap:7px;margin:0 0 10px;position:sticky;top:56px;background:var(--bg);padding:8px 0;z-index:20}
.chip{border:1px solid var(--line);background:var(--card);color:var(--txt);border-radius:999px;padding:5px 12px;font-family:inherit;font-size:13px;cursor:pointer}
.chip b{color:var(--muted);font-weight:700;margin-inline-start:4px}
.chip.on{background:var(--pri);color:#fff;border-color:var(--pri)}
.chip.on b{color:#e5edff}
.tools{display:flex;gap:8px;flex-wrap:wrap;margin:4px 0 14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:12px 14px;margin-bottom:10px}
.chead{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px}
.qno{background:var(--prisoft);color:var(--pri);font-weight:800;border-radius:8px;padding:1px 8px;font-size:13px}
.badge{background:var(--okbg);color:var(--ok);border-radius:999px;padding:1px 10px;font-size:12px;font-weight:700}
.badge.none{background:var(--warnbg);color:var(--warn)}
.tag{margin-inline-start:auto;font-size:11.5px;color:var(--muted)}
.qtext{font-weight:700;font-size:15px;margin:2px 0 8px}
.given{background:var(--bg);border:1px dashed var(--line);border-radius:10px;padding:7px 10px;font-size:13.5px;margin-bottom:8px}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:8px}
.opt{border:1px solid var(--line);background:var(--card);color:var(--txt);border-radius:10px;padding:8px 10px;font-family:inherit;font-size:14px;text-align:start;cursor:pointer;display:flex;gap:8px}
.opt .lb{color:var(--muted);font-weight:800}
.opt.ok{background:var(--okbg);border-color:var(--ok);color:var(--ok)}
.opt.bad{background:var(--badbg);border-color:var(--bad);color:var(--bad)}
.opt.sel{border-color:var(--pri)}
.tfrow{display:flex;gap:8px;margin-bottom:8px}
.tfrow .opt{flex:1;justify-content:center;font-weight:700}
.ansbox{border-radius:12px;padding:10px 12px;margin-top:8px;font-size:14px;border:1px solid var(--line);background:var(--bg)}
.ans-line{font-weight:800;margin:0 0 6px}
.explain-link{border:1px solid var(--line);background:var(--card);color:var(--pri);border-radius:10px;padding:5px 12px;font-family:inherit;font-size:13px;cursor:pointer;font-weight:700}
.explain-body{margin-top:8px;font-size:13.5px;border-top:1px solid var(--line);padding-top:8px}
.explain-body ol{margin:0;padding-inline-start:20px}
.explain-body li{margin:3px 0}
.srcline{margin-top:6px;font-size:12px;color:var(--muted)}
.empty{text-align:center;color:var(--muted);padding:24px;font-size:14px}
.count{font-size:13px;color:var(--muted);margin:0 0 10px}
@media(max-width:640px){.tiles{grid-template-columns:repeat(2,1fr)}.opts{grid-template-columns:1fr}.brand{font-size:13.5px}.chips{top:52px}}
"""

JS = """
const ITEMS = __DATA__;
const LECNAME = {1:"م1",2:"م2",3:"م3",4:"م4",5:"م5",6:"م6",7:"م7",8:"م8",9:"م9",10:"م10"};
const SRC = {file:"الإجابة من ملف المراجعة", calc:"الإجابة محسوبة من قانون المحاضرة", lec:"الإجابة من المحاضرة (الملف مش محددها)"};
let sec = "tf", lec = "all";
const answered = {}, revealed = {};

function card(it){
  const lecBadge = it.lec ? '<span class="badge">المحاضرة '+it.lec+'</span>' : '<span class="badge none">غير محدد المحاضرة</span>';
  let h = '<div class="card" id="c-'+it.k+'">';
  h += '<div class="chead"><span class="qno">'+(it.sec==="tf"?"بند ":it.sec==="mcq"?"س":it.sec==="calc"?"مسألة ":"مثال ")+it.n+'</span>'+lecBadge+'<span class="tag">'+SRC[it.src]+'</span></div>';
  h += '<div class="qtext">'+it.q+'</div>';
  if(it.given) h += '<div class="given" dir="auto">'+it.given+'</div>';
  if(it.sec==="tf"){
    h += '<div class="tfrow">';
    h += '<button class="opt" data-k="'+it.k+'" data-o="1"><span>✔ صح</span></button>';
    h += '<button class="opt" data-k="'+it.k+'" data-o="0"><span>✘ خطأ</span></button>';
    h += '</div>';
  } else if(it.sec==="mcq"){
    h += '<div class="opts">';
    it.opts.forEach((o,i)=>{
      h += '<button class="opt" data-k="'+it.k+'" data-o="'+i+'"><span class="lb">'+["أ)","ب)","ج)","د)"][i]+'</span><span>'+o+'</span></button>';
    });
    h += '</div>';
  } else {
    h += '<button class="explain-link" data-rev="'+it.k+'">عرض الحل</button>';
  }
  h += '<div class="ansbox" id="a-'+it.k+'" style="display:none"></div>';
  h += '</div>';
  return h;
}

function ansHtml(it){
  const picked = answered[it.k];
  let ok = "";
  if(it.sec==="tf" && picked!==undefined) ok = (picked===it.ans) ? "✔ إجابتك صحيحة" : "✘ إجابتك غير صحيحة";
  if(it.sec==="mcq" && picked!==undefined) ok = (picked===it.ans) ? "✔ إجابتك صحيحة" : "✘ إجابتك غير صحيحة";
  let h = "";
  if(ok) h += '<div class="'+(ok[0]==="✔"?"":"")+'" style="font-weight:800;color:'+(ok[0]==="✔"?"var(--ok)":"var(--bad)")+'">'+ok+'</div>';
  h += '<p class="ans-line">الإجابة الصحيحة: '+it.ansTxt+'</p>';
  h += '<button class="explain-link" data-ex="'+it.k+'">عرض الشرح</button>';
  h += '<div class="explain-body" id="e-'+it.k+'" style="display:none"><ol>'+it.steps.map(s=>'<li dir="auto">'+s+'</li>').join('')+'</ol><div class="srcline">'+SRC[it.src]+(it.lec?' — المحاضرة '+it.lec:'')+'</div></div>';
  return h;
}

function paint(){
  const list = ITEMS.filter(it => it.sec===sec && (lec==="all" || String(it.lec)===lec));
  const box = document.getElementById("list");
  box.innerHTML = list.length ? list.map(card).join("") : '<div class="empty">مفيش بنود في التصنيف ده.</div>';
  document.getElementById("count").textContent = "بيظهر دلوقتي " + list.length + " بند من " + ITEMS.length;
  list.forEach(it=>{
    if(revealed[it.k]) show(it.k);
    if(answered[it.k]!==undefined) mark(it.k);
  });
}

function show(k){
  const it = ITEMS.find(x=>x.k===k);
  const a = document.getElementById("a-"+k);
  if(!a) return;
  a.style.display="block";
  a.innerHTML = ansHtml(it);
  revealed[k]=1;
}

function mark(k){
  const it = ITEMS.find(x=>x.k===k);
  const picked = answered[k];
  const cardEl = document.getElementById("c-"+k);
  if(!cardEl) return;
  cardEl.querySelectorAll(".opt").forEach(b=>{
    const o = Number(b.dataset.o);
    b.classList.remove("ok","bad","sel");
    if(o===it.ans) b.classList.add("ok");
    else if(o===picked) b.classList.add("bad");
  });
  show(k);
}

document.addEventListener("click", (ev)=>{
  const t = ev.target.closest("button");
  if(!t) return;
  if(t.dataset.o!==undefined && t.dataset.k){
    const k = t.dataset.k, it = ITEMS.find(x=>x.k===k);
    answered[k] = Number(t.dataset.o);
    revealed[k]=1;
    mark(k);
  } else if(t.dataset.rev){ revealed[t.dataset.rev]=1; show(t.dataset.rev); }
  else if(t.dataset.ex){
    const e = document.getElementById("e-"+t.dataset.ex);
    if(e){ const open = e.style.display!=="none"; e.style.display = open?"none":"block"; t.textContent = open?"عرض الشرح":"إخفاء الشرح"; }
  }
});

document.getElementById("showAll").addEventListener("click", ()=>{ ITEMS.forEach(it=>{revealed[it.k]=1; show(it.k);}); });
document.getElementById("hideAll").addEventListener("click", ()=>{
  ITEMS.forEach(it=>{ delete revealed[it.k]; delete answered[it.k]; });
  paint();
});
document.querySelectorAll(".seg button").forEach(b=>{
  b.addEventListener("click", ()=>{
    document.querySelectorAll(".seg button").forEach(x=>x.classList.remove("on"));
    b.classList.add("on");
    sec = b.dataset.sec; paint(); window.scrollTo({top:0,behavior:"smooth"});
  });
});
document.querySelectorAll(".chip").forEach(c=>{
  c.addEventListener("click", ()=>{
    document.querySelectorAll(".chip").forEach(x=>x.classList.remove("on"));
    c.classList.add("on");
    lec = c.dataset.lec; paint();
  });
});
paint();
"""

chips = ['<button class="chip on" data-lec="all">كل البنود<b>%d</b></button>' % total]
for i in range(1, 11):
    chips.append('<button class="chip" data-lec="%d">%s<b>%d</b></button>' % (i, LEC_NAMES[i], lec_counts.get(i, 0)))
chips.append('<button class="chip" data-lec="null">غير محدد<b>%d</b></button>' % lec_counts.get(None, 0))

HTML = """<!doctype html>
<html dir="rtl" lang="ar">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>بنك أسئلة مراجعة المحاضرة 11 — بالإجابات | تحليل إحصائي</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet" />
<style>__CSS__</style>
</head>
<body>
<div class="topbar">
  <a class="ibtn" href="index.html">← بنك الأسئلة</a>
  <div class="brand">بنك أسئلة مراجعة المحاضرة 11</div>
  <button class="ibtn" id="themeBtn" onclick="document.documentElement.dataset.theme = document.documentElement.dataset.theme==='dark'?'':'dark'">🌙</button>
</div>
<div class="wrap">
  <h1>بنك أسئلة مراجعة المحاضرة 11 — بالإجابات والشرح</h1>
  <p class="lead">كل بنود ملف المراجعة (42 سلايد) بقت أسئلة في الموقع، وجنب كل سؤال رقم المحاضرة اللي مصدره منها (1–10)، والإجابة والشرح.</p>

  <div class="tiles">
    <div class="tile a"><b>__TOTAL__</b><span>إجمالي البنود</span></div>
    <div class="tile b"><b>__CTF__</b><span>صح / خطأ</span></div>
    <div class="tile a"><b>__CM__</b><span>اختيار من متعدد</span></div>
    <div class="tile c"><b>__CC__</b><span>مسائل حسابية</span></div>
  </div>

  <div class="legend">
    <b>مصدر الإجابة:</b> الإجابة بتتاخد من ملف المراجعة نفسه لو مكتوبة فيه (بنود صح/خطأ معلّمة في الملف، والاختياري الصح تحته خط)، ولو الملف سايبها فاضية بتتحسب من قانون المحاضرة وبيتكتب ده في الشرح. البنود اللي ملهاش محاضرة من 1–10 (بنود SPSS) متعلّمة «غير محدد المحاضرة» ومحصلتش تخمين.
  </div>

  <div class="seg">
    <button class="on" data-sec="tf">صح/خطأ<span>__CTF__</span></button>
    <button data-sec="mcq">اختيار من متعدد<span>__CM__</span></button>
    <button data-sec="calc">مسائل حسابية<span>__CC__</span></button>
    <button data-sec="ex">أمثلة محلولة<span>__CEX__</span></button>
  </div>

  <div class="chips">
    __CHIPS__
  </div>

  <div class="tools">
    <button class="ibtn" id="showAll">إظهار كل الإجابات</button>
    <button class="ibtn" id="hideAll">إخفاء الكل والبدء من جديد</button>
  </div>

  <p class="count" id="count"></p>
  <div id="list"></div>

  <div class="legend" style="margin-top:16px">
    <b>ملاحظات مهمة:</b>
    <div>• المسائل الحسابية (19 بند) الاختيارات بتاعتها فاضية في ملف المراجعة، فالحل فيها محسوب من قوانين المحاضرات وبيتكتب خطوة بخطوة.</div>
    <div>• في مثالين لمجموعتين (السباحة، والكتب/المشاريع) الرقم المطبوع في الملف لـ t المحسوبة (5.07)؛ لو حسبتها بقانون المحاضرة على معطيات المسألة تطلع 5.25 و 4.73 على الترتيب — القرار نفسه في الحالتين (رفض فرض العدم).</div>
    <div>• البند 41 (الوسط = الوسيط = المنوال ← التوزيع طبيعي) إجابته مش معلّمة في الملف، وأخدناها من المحاضرة 10.</div>
    <div>• صفحة <a href="review-sources.html">مصادر الأسئلة</a> فيها تفصيل ليه كل سؤال راجع لمحاضرة معينة.</div>
  </div>
</div>
<script>__JS__</script>
</body>
</html>
"""

HTML = (HTML.replace("__CSS__", CSS)
            .replace("__JS__", JS.replace("__DATA__", DATA))
            .replace("__TOTAL__", str(total))
            .replace("__CTF__", str(counts["tf"]))
            .replace("__CM__", str(counts["mcq"]))
            .replace("__CC__", str(counts["calc"]))
            .replace("__CEX__", str(counts["ex"]))
            .replace("__CHIPS__", "".join(chips)))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sa", "review-bank.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML)
print("total", total, counts, "lec", lec_counts)
print("wrote", os.path.abspath(out), len(HTML))
