# -*- coding: utf-8 -*-
"""بيبني صفحة مستقلة «review-gaps.html» فيها الأسئلة الإضافية اللي بتغطي ثغرات البنك.
مش بيلمس review-bank.html ولا index.html ولا review-sources.html.
بياخد نفس CSS/JS من gen_bank.py عشان الشكل يفضل زي ما هو بالظبط.
"""
import json, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gaps_tf import TF, MCQ
from gaps_calc import CALC, EX

LEC_NAMES = {1: "م1", 2: "م2", 3: "م3", 4: "م4", 5: "م5",
             6: "م6", 7: "م7", 8: "م8", 9: "م9", 10: "م10"}

items = []
for n, q, ans, lec, why, src in TF:
    items.append({"k": "tf%d" % n, "sec": "tf", "n": n, "lec": lec, "q": q,
                  "opts": None, "ans": 1 if ans else 0,
                  "ansTxt": "صح" if ans else "خطأ",
                  "src": src, "steps": [why], "given": None})
for n, q, opts, ai, lec, steps, note, src in MCQ:
    items.append({"k": "mcq%d" % n, "sec": "mcq", "n": n, "lec": lec, "q": q,
                  "opts": opts, "ans": ai,
                  "ansTxt": "(%s) %s" % (["أ", "ب", "ج", "د"][ai], opts[ai]),
                  "src": src, "steps": steps + ([note] if note else []), "given": None})
for n, q, given, ansTxt, lec, steps in CALC:
    items.append({"k": "calc%d" % n, "sec": "calc", "n": n, "lec": lec, "q": q,
                  "opts": None, "ans": None, "ansTxt": ansTxt,
                  "src": "calc", "steps": steps, "given": given})
for n, q, given, ansTxt, lec, steps in EX:
    items.append({"k": "ex%d" % n, "sec": "ex", "n": n, "lec": lec, "q": q,
                  "opts": None, "ans": None, "ansTxt": ansTxt,
                  "src": "file", "steps": steps, "given": given})

counts = {"tf": 0, "mcq": 0, "calc": 0, "ex": 0}
lec_counts = {}
for it in items:
    counts[it["sec"]] += 1
    lec_counts[it["lec"]] = lec_counts.get(it["lec"], 0) + 1
total = len(items)
DATA = json.dumps(items, ensure_ascii=False)

# نفس CSS/JS بتاع البنك الأصلي
src = open(os.path.join(HERE, "gen_bank.py"), encoding="utf-8").read()
CSS = re.search(r'CSS = """(.*?)"""', src, re.S).group(1)
JS = re.search(r'JS = """(.*?)"""', src, re.S).group(1)
# تعديلات الصفحة دي بس: 5 بطاقات في صف واحد، ووصف مصدر الإجابة
CSS += "\n.tiles{grid-template-columns:repeat(5,1fr)}\n@media(max-width:640px){.tiles{grid-template-columns:repeat(2,1fr)}}\n"
JS = JS.replace('file:"الإجابة من ملف المراجعة"', 'file:"الإجابة من سلايدات المحاضرة"')

chips = ['<button class="chip on" data-lec="all">كل البنود<b>%d</b></button>' % total]
for i in sorted(lec_counts):
    chips.append('<button class="chip" data-lec="%d">%s<b>%d</b></button>' % (i, LEC_NAMES[i], lec_counts[i]))

tiles = "".join(
    '<div class="tile %s"><b>%d</b><span>%s</span></div>' % ("a" if i % 2 == 0 else "b", lec_counts[i], LEC_NAMES[i])
    for i in sorted(lec_counts))

HTML = """<!doctype html>
<html dir="rtl" lang="ar">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>أسئلة إضافية — تغطية ثغرات بنك المراجعة | تحليل إحصائي</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet" />
<style>__CSS__</style>
</head>
<body>
<div class="topbar">
  <a class="ibtn" href="review-bank.html">← بنك الأسئلة</a>
  <div class="brand">أسئلة إضافية — تغطية الثغرات</div>
  <button class="ibtn" id="themeBtn" onclick="document.documentElement.dataset.theme = document.documentElement.dataset.theme==='dark'?'':'dark'">🌙</button>
</div>
<div class="wrap">
  <h1>أسئلة إضافية لتغطية اللي البنك سايبه</h1>
  <p class="lead">__TOTAL__ بند جديد من سلايدات المحاضرات نفسها (م1، م3، م4، م5، م10) في نفس شكل بنك الأسئلة، بنفس ترقيم البنك مكمّل عليه. الصفحة دي منفصلة، والبنك الأصلي زي ما هو.</p>

  <div class="tiles">__TILES__</div>

  <div class="legend">
    <b>التركيز:</b> م5 كاي تربيع (الأنواع، شروط الاستخدام، قانون 2×2، مثال الجدول، درجات الحرية والقيمة الجدولية) · م4 العينتان المترابطتان وجدول حالات حساب الفروق · م10 التوزيع الطبيعي عمليًا · م1 جدول حساب التباين والانحراف المعياري ومميزات/عيوب المقاييس · م3 جدول «إزاي أختار الاختبار المناسب؟» والأمثلة الناقصة.
  </div>

  <div class="seg">
    <button class="on" data-sec="tf">صح/خطأ<span>__CTF__</span></button>
    <button data-sec="mcq">اختيار من متعدد<span>__CM__</span></button>
    <button data-sec="calc">مسائل حسابية<span>__CC__</span></button>
    <button data-sec="ex">أمثلة محلولة<span>__CEX__</span></button>
  </div>

  <div class="chips">__CHIPS__</div>

  <div class="tools">
    <button class="ibtn" id="showAll">إظهار كل الإجابات</button>
    <button class="ibtn" id="hideAll">إخفاء الكل والبدء من جديد</button>
  </div>

  <p class="count" id="count"></p>
  <div id="list"></div>

  <div class="legend" style="margin-top:16px">
    <b>حاجات لازم تعرفها عن الأسئلة دي:</b>
    <div>• <b>ذات الحدين وبواسون:</b> سلايد 31 في محاضرة 10 فيها العنوانين بس وفاضية (مفيش أي محتوى). فمفيش أسئلة عليهم «من الملف» — اللي موجود هو أسئلة على التجارب المتكررة اللي المحاضرة نفسها حلّتها (رمي العملة 3 مرات، ورمي النرد مرتين وعدد ظهور 6)، وهي نفس فكرة ذات الحدين. بواسون مالوش أي محتوى في المحاضرة.</div>
    <div>• <b>التوزيع الطبيعي:</b> المحاضرة بتحسب بالمساحات (68.2% / 95.4% / 99.7% وجزئياتها 34.1 و13.6 و2.1 و0.1)، ومفيش جدول Z كامل في السلايدات — قيم Z الجدولية زي 1.96 و1.645 بتظهر في محاضرة 3 بس.</div>
    <div>• <b>مثال التدخين (2×2):</b> مجموع خلايا الجدول 159 مش 195، والتعويض الصحيح في القانون بيدي χ² ≈ 49.8 (نرفض H₀)، بينما الملف مكتوب فيه 2.968 ونقبل H₀. اتعامل مع القانون والتعويض الصح.</div>
    <div>• <b>مثال العينتين المستقلتين (Z):</b> الملف مكتوب −3.5، والتعويض بيدي −3.59، والقرار واحد (رفض H₀).</div>
    <div>• الترقيم مكمّل للبنك: صح/خطأ من 48، اختيار من متعدد من 7، المسائل من 26، الأمثلة من 26 — عشان مفيش تكرار في المفاتيح لو الصفحتين اتحطوا مع بعض.</div>
  </div>
</div>
<script>__JS__</script>
</body>
</html>
"""

HTML = (HTML.replace("__CSS__", CSS)
            .replace("__JS__", JS.replace("__DATA__", DATA))
            .replace("__TOTAL__", str(total))
            .replace("__TILES__", tiles)
            .replace("__CTF__", str(counts["tf"]))
            .replace("__CM__", str(counts["mcq"]))
            .replace("__CC__", str(counts["calc"]))
            .replace("__CEX__", str(counts["ex"]))
            .replace("__CHIPS__", "".join(chips)))

out = os.path.join(HERE, "..", "sa", "review-gaps.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML)
print("total", total, counts)
print("per lecture", {LEC_NAMES[k]: v for k, v in sorted(lec_counts.items())})
print("wrote", os.path.abspath(out), len(HTML))
