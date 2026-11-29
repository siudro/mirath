# -*- coding: utf-8 -*-
"""build_ar.py — مستند تسليم مِيراث (العربية) — تصميم كامل.

Run:  python3 tools/build_ar.py
Out:  docs/LLM_Mirath_AR.pdf
"""
import os
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, KeepTogether, PageBreak,
                                NextPageTemplate)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon, Circle, Group
from reportlab.graphics.charts.piecharts import Pie
from arabic_reshaper import reshape
from bidi.algorithm import get_display

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FONT = next((f for f in [
    "/home/okal/.fonts/NotoNaskhArabic.ttf",
    "/usr/share/fonts/truetype/noto/NotoNaskhArabic-Regular.ttf",
] if os.path.exists(f)), None)
if not FONT:
    raise SystemExit("Arabic font not found. Install fonts-noto-core.")
pdfmetrics.registerFont(TTFont("A", FONT))
pdfmetrics.registerFont(TTFont("AB", FONT))

# ─── palette ───
DEEP = colors.HexColor("#0d2b21")
GREEN = colors.HexColor("#1f6f4f")
MINT = colors.HexColor("#3fa37a")
SAGE = colors.HexColor("#e8f3ec")
CREAM = colors.HexColor("#fbfdfc")
INK = colors.HexColor("#10201a")
GREY = colors.HexColor("#5f7a6d")
GOLD = colors.HexColor("#c39b4a")
RULE = colors.HexColor("#cfe0d6")


def ar(t):
    return get_display(reshape(str(t or "")))


def clean(t):
    t = str(t or "")
    t = t.replace("<i>", "«").replace("</i>", "»")
    t = re.sub(r"<b>(.+?)</b>", r"\1", t, flags=re.S)
    t = re.sub(r"</?b>", "", t)
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return t


ST = {
    "cover_t": ParagraphStyle("ct", fontName="AB", fontSize=40, leading=56,
                              alignment=TA_CENTER, textColor=CREAM, spaceAfter=6),
    "cover_s": ParagraphStyle("cs", fontName="A", fontSize=13, leading=24,
                              alignment=TA_CENTER, textColor=colors.HexColor("#a9d4bd")),
    "cover_m": ParagraphStyle("cm", fontName="A", fontSize=10, leading=20,
                              alignment=TA_CENTER, textColor=colors.HexColor("#7fae96")),
    "h1": ParagraphStyle("h1", fontName="AB", fontSize=17, leading=28,
                         textColor=CREAM, alignment=TA_RIGHT),
    "h2": ParagraphStyle("h2", fontName="AB", fontSize=12.5, leading=20,
                         textColor=GREEN, alignment=TA_RIGHT, spaceBefore=10, spaceAfter=5),
    "b": ParagraphStyle("b", fontName="A", fontSize=10.2, leading=18.5,
                        textColor=INK, alignment=TA_RIGHT, spaceAfter=7),
    "li": ParagraphStyle("li", fontName="A", fontSize=10.2, leading=18.5,
                         textColor=INK, alignment=TA_RIGHT, rightIndent=14, spaceAfter=4),
    "sm": ParagraphStyle("sm", fontName="A", fontSize=8.4, leading=14,
                         textColor=GREY, alignment=TA_RIGHT, spaceAfter=4),
    "cap": ParagraphStyle("cap", fontName="A", fontSize=8, leading=13,
                          alignment=TA_CENTER, textColor=GREY, spaceBefore=3),
    "cell": ParagraphStyle("c", fontName="A", fontSize=8.4, leading=14,
                           textColor=INK, alignment=TA_RIGHT),
    "cellb": ParagraphStyle("cb", fontName="AB", fontSize=8.4, leading=14,
                            textColor=CREAM, alignment=TA_RIGHT),
    "kpi_n": ParagraphStyle("kn", fontName="AB", fontSize=22, leading=26,
                            alignment=TA_CENTER, textColor=GREEN),
    "kpi_l": ParagraphStyle("kl", fontName="A", fontSize=8, leading=13,
                            alignment=TA_CENTER, textColor=GREY),
}


def P(t, s="b"):
    """جملة واحدة لكل فقرة: التشكيل العربي لا يلفّ جيدًا عبر عدة أسطر،
    فتقسيم الفقرة إلى جمل يشكّل كل واحدة منفصلة ويحفظ الترتيب."""
    text = clean(t)
    parts = re.split(r"(?<=[.؟!])\s+", text.strip())
    frags = [ar(x) for x in parts if x.strip()]
    return Paragraph("<br/>".join(frags), ST[s])


def LI(t):
    return Paragraph(ar("• " + clean(t)), ST["li"])


# ─── page decorations ───

def cover_bg(canv, doc):
    canv.saveState()
    w, h = A4
    canv.setFillColor(DEEP)
    canv.rect(0, 0, w, h, fill=1, stroke=0)
    # soft arcs
    canv.setFillColor(colors.HexColor("#13402f"))
    canv.circle(w * 0.85, h * 0.88, 120 * mm, fill=1, stroke=0)
    canv.setFillColor(colors.HexColor("#0f3628"))
    canv.circle(w * 0.1, h * 0.12, 95 * mm, fill=1, stroke=0)
    canv.setStrokeColor(colors.HexColor("#2a6a50"))
    canv.setLineWidth(0.8)
    for i in range(3):
        canv.circle(w * 0.5, h * 0.62, (38 + i * 13) * mm, fill=0, stroke=1)
    canv.restoreState()


def body_bg(canv, doc):
    canv.saveState()
    w, h = A4
    canv.setFillColor(CREAM)
    canv.rect(0, 0, w, h, fill=1, stroke=0)
    # side accent bar (RTL: right edge)
    canv.setFillColor(GREEN)
    canv.rect(w - 6 * mm, 0, 6 * mm, h, fill=1, stroke=0)
    canv.setFillColor(MINT)
    canv.rect(w - 6 * mm, h * 0.62, 6 * mm, h * 0.12, fill=1, stroke=0)
    # footer
    canv.setFont("A", 8)
    canv.setFillColor(GREY)
    canv.drawRightString(w - 14 * mm, 10 * mm, ar("مِيراث — WAICY 2026"))
    canv.drawString(14 * mm, 10 * mm, str(doc.page))
    canv.setStrokeColor(RULE)
    canv.line(14 * mm, 14 * mm, w - 14 * mm, 14 * mm)
    canv.restoreState()


# ─── components ───

def band(title):
    """شريط عنوان أخضر بعرض الصفحة."""
    t = Table([[Paragraph(ar(title), ST["h1"])]],
              colWidths=[166 * mm], rowHeights=[13 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), GREEN),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return t


def kpis(items):
    """بطاقات أرقام."""
    cells = []
    for n, label in items:
        inner = Table([[Paragraph(ar(n), ST["kpi_n"])],
                       [Paragraph(ar(label), ST["kpi_l"])]],
                      colWidths=[37 * mm])
        inner.setStyle(TableStyle([
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("TOPPADDING", (0, 0), (-1, 0), 6),
            ("BOTTOMPADDING", (0, -1), (-1, -1), 6),
            ("BOX", (0, 0), (-1, -1), 0.6, RULE),
            ("BACKGROUND", (0, 0), (-1, -1), SAGE),
        ]))
        cells.append(inner)
    t = Table([cells], colWidths=[40 * mm] * len(cells))
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 1.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1.5),
    ]))
    return t


def data_table(rows, widths, head_bg=GREEN):
    data = [[Paragraph(ar(c), ST["cellb"] if i == 0 else ST["cell"]) for c in r]
            for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), head_bg),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SAGE]),
    ]))
    return t


def verdict_badge(v):
    m = {"verified": ("✅", colors.HexColor("#1f7a45")),
         "promising": ("⚠️", colors.HexColor("#a4711f")),
         "lab": ("⚠️", colors.HexColor("#8a6d3b")),
         "none": ("✘", colors.HexColor("#a33b2b"))}
    mark, col = m.get(v, ("•", GREY))
    return Paragraph(ar(mark), ParagraphStyle("vb", fontName="A", fontSize=11,
                                              textColor=col, alignment=TA_CENTER))


def flow_diagram(width=164 * mm, height=42 * mm):
    """مخطط مسار الوكيل — سبع مراحل."""
    d = Drawing(width, height)
    stages = [
        ("المستخدم", colors.HexColor("#dbeafe")),
        ("فرز الخطورة", colors.HexColor("#fde8e8")),
        ("قاعدة الأدلة", colors.HexColor("#e2f2e6")),
        ("الكاتب", colors.HexColor("#e5eaf7")),
        ("المدقّق", colors.HexColor("#fdf2dc")),
        ("١٣ بوابة", colors.HexColor("#fde8e8")),
        ("الرد", colors.HexColor("#e2f2e6")),
    ]
    n = len(stages)
    bw, gap = 20 * mm, 3.2 * mm
    total = n * bw + (n - 1) * gap
    x0 = (width - total) / 2
    y = height / 2 - 7 * mm
    bh = 14 * mm
    prev = None
    for i, (label, col) in enumerate(stages):
        x = x0 + i * (bw + gap)
        d.add(Rect(x, y, bw, bh, fillColor=col, strokeColor=RULE,
                   strokeWidth=0.6, rx=2.5, ry=2.5))
        d.add(String(x + bw / 2, y + bh / 2 - 2, ar(label), fontName="A",
                     fontSize=6.4, textAnchor="middle", fillColor=INK))
        if prev is not None:
            d.add(Line(prev, y + bh / 2, x, y + bh / 2, strokeColor=MINT, strokeWidth=1.1))
            d.add(Polygon([x - 0.2, y + bh / 2, x - 2.2, y + bh / 2 + 1.4,
                           x - 2.2, y + bh / 2 - 1.4], fillColor=MINT, strokeColor=None))
        prev = x + bw
    return d


def donut(width=70 * mm, height=52 * mm):
    """دائرة نسب الأدلة."""
    d = Drawing(width, height)
    pie = Pie()
    pie.x, pie.y = 4 * mm, 4 * mm
    pie.width = pie.height = 42 * mm
    pie.data = [3, 8, 9, 3]
    pie.labels = None
    pie.slices.strokeColor = colors.white
    pie.slices.strokeWidth = 1.2
    for i, c in enumerate([colors.HexColor("#1f7a45"), colors.HexColor("#c39b4a"),
                           colors.HexColor("#8a6d3b"), colors.HexColor("#a33b2b")]):
        pie.slices[i].fillColor = c
    pie.innerRadiusFraction = 0.58
    d.add(pie)
    d.add(String(pie.x + pie.width / 2, pie.y + pie.height / 2 - 2,
                 ar("٢٣"), fontName="AB", fontSize=13, textAnchor="middle", fillColor=GREEN))
    return d


# ─── content ───

def build(out):
    doc = BaseDocTemplate(out, pagesize=A4,
                          rightMargin=22 * mm, leftMargin=22 * mm,
                          topMargin=16 * mm, bottomMargin=20 * mm,
                          title="مِيراث — مستند التسليم")

    cover_frame = Frame(18 * mm, 18 * mm, A4[0] - 36 * mm, A4[1] - 36 * mm, id="cover")
    body_frame = Frame(22 * mm, 20 * mm, A4[0] - 44 * mm, A4[1] - 38 * mm, id="body")

    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[cover_frame], onPage=cover_bg),
        PageTemplate(id="Body", frames=[body_frame], onPage=body_bg),
    ])

    f = []

    # ═══ الغلاف ═══
    f.append(Spacer(1, 52 * mm))
    f.append(P("مِيراث", "cover_t"))
    f.append(Spacer(1, 4 * mm))
    f.append(P("مساعد للعناية الآمنة بالجروح", "cover_s"))
    f.append(Spacer(1, 2 * mm))
    f.append(P("التراث للسياق، والعلم للقرار", "cover_m"))
    f.append(Spacer(1, 34 * mm))
    f.append(P("مسار LLM & AI Agent", "cover_m"))
    f.append(P("WAICY 2026", "cover_m"))
    f.append(Spacer(1, 3 * mm))
    f.append(P("حنين محمد", "cover_s"))
    f.append(NextPageTemplate("Body"))
    f.append(PageBreak())

    # ═══ ١ الخدمة ═══
    f.append(band("١ · الخدمة"))
    f.append(Spacer(1, 5 * mm))
    f.append(kpis([
        ("٢٣", "مادة في القاعدة"),
        ("١٣", "بوابة أمان"),
        ("١٧٩", "اختبارًا"),
        ("٢", "لغة واجهة"),
    ]))
    f.append(Spacer(1, 6 * mm))

    f.append(P("مِيراث مساعد محادثة للعناية بالجروح، موجّه لمن لا يستطيع الوصول إلى مساعدة طبية بسرعة: القرى النائية، والمناطق المقطوعة بسبب النزاع، والأماكن التي يكون فيها أقرب مستشفى خطرًا في حدّ ذاته. لهؤلاء، الجرح البسيط ليس حدثًا بسيطًا: الجرح غير المعالَج يتلوّث، والالتهاب بلا طبيب قد ينهي حياة."))
    f.append(P("يتعامل مِيراث مع جميع أنواع الجروح: الخدوش، والجروح السطحية، وجروح الوخز، والعضّات، والحروق الخفيفة، والدمامل الصغيرة. ويحدّد تكرار الاستخدام — «استخدم المرهم مرتين في اليوم». ولا يشخّص، ولا يسمّي دواءً، ولا يعطي جرعة دوائية."))
    f.append(Spacer(1, 6 * mm))

    f.append(P("مسار الرد — ثلاث مراحل", "h2"))
    f.append(flow_diagram())
    f.append(P("شكل ١. لا يصل شيء إلى المستخدم قبل اجتياز البوابات الثلاث عشرة.", "cap"))
    f.append(Spacer(1, 5 * mm))

    f.append(P("المراحل الثلاث بحسب نوع الإصابة", "h2"))
    f.append(data_table([
        ["نوع الإصابة", "ما يقدّمه مِيراث", "الطب القديم"],
        ["بسيطة (خدش، جرح سطحي)", "إسعاف أولي، ثم توصية موثّقة بتكرارها", "✅ مسموح مع الدليل"],
        ["خطيرة (جرح عميق، نزيف غزير)", "إسعاف + إحالة للطبيب فورًا + منع المواد داخل الجرح", "⚠️ بعد الالتئام فقط، في نفس الرد"],
        ["طارئة (انفجار، نزيف جارٍ)", "إسعاف + طوارئ، لا شيء آخر", "✘ ممنوع تمامًا"],
        ["بعد الالتئام (ندبة)", "عناية بالندبة", "✅ سيليكون ثم آذريون مع الدليل"],
    ], [38 * mm, 74 * mm, 54 * mm]))
    f.append(Spacer(1, 5 * mm))

    f.append(P("ما يضيفه مِيراث هو الحكم. من يحمل جرحًا لديه بالفعل وصول إلى المعلومات؛ ما يفتقده هو وسيلة التمييز بين الممارسة السليمة وغيرها. الممارسات التراثية مألوفة وتُنقل بثقة، لكنها تخلط ما يدعمه العلم بما لا يدعمه."))
    f.append(P("مِيراث يرتّب تلك المعرفة، ويعلن حكمه على كل مادة، مع الدليل وراءه."))

    # ═══ ٢ الدافع ═══
    f.append(band("٢ · الدافع"))
    f.append(Spacer(1, 5 * mm))
    f.append(P("بنيت مِيراث لأن هناك شيئًا لم أستطع التوقف عن التفكير فيه: في المناطق النائية، وفي أماكن الحرب التي فقدت كل شيء، يُصاب الناس ولا يملكون شيئًا — لا عيادة، ولا مستلزمات، وغالبًا لا أحد يعرف ما يفعل."))
    f.append(P("الجرح الذي يكون بسيطًا في أي مكان آخر يتحول إلى التهاب، والالتهاب يتحول إلى موت. أردت أن أساعد الناس هناك بالأشياء المتاحة عندي فعلًا: مساعد يعمل من الهاتف."))
    f.append(Spacer(1, 3 * mm))
    f.append(P("والسبب الثاني هو الذي شكّل التصميم", "h2"))
    f.append(P("في تلك المناطق نفسها توجد ممارسات كثيرة يعتقد الناس أنها من الطب القديم، وهي ليست كذلك — بعضها ليس من الطب القديم إطلاقًا، وبعضها يزيد الجرح سوءًا."))
    f.append(P("وفي الوقت نفسه، الممارسات التي حفظها التراث حقًا وأثبتها العلم بعد ذلك مخلوطة مع الباقي بلا وسيلة للتمييز. لذلك كان على المساعد أن يفعل شيئين معًا: أن ينصح بما يدعمه الدليل، وأن يسمّي ما لا يدعمه."))
    f.append(Spacer(1, 4 * mm))

    quote = Table([[Paragraph(ar("هدفك مساعدة الإنسان وحمايته، وليس إثبات صحة الطب القديم أو الدفاع عنه."), ST["b"])]],
                  colWidths=[156 * mm])
    quote.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAGE),
        ("LINEBEFORE", (0, 0), (0, -1), 3, GOLD),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    f.append(quote)
    f.append(P("— من ملاحظات تصميم المشروع", "cap"))

    f.append(PageBreak())

    # ═══ ٣ عملية التصميم ═══
    f.append(band("٣ · عملية التصميم التكراري"))
    f.append(Spacer(1, 5 * mm))

    f.append(P("الفكرة", "h2"))
    f.append(P("بدأ المشروع بملاحظة أن المعرفة بالعناية بالجروح متاحة على نطاق واسع لكنها غير مرتّبة. رُفض المفهوم الأولي لمساعد طب تقليدي عام لأنه أوسع من أن يُتحقق منه، وتم تضييقه إلى العناية بالجروح."))

    f.append(P("قاعدة المعرفة — ٢٣ مادة بحكمها", "h2"))
    f.append(donut())
    f.append(Spacer(1, 2 * mm))
    f.append(data_table([
        ["الممارسة", "الحكم", "الأساس"],
        ["الماء النظيف", "✅ مثبتة", "WHO"],
        ["العسل الطبي", "✅ مثبتة (حروق)", "Cochrane · PMID 42099328"],
        ["جل السيليكون", "✅ مثبتة (ندوب)", "PMID 25068543 · 32932267"],
        ["الآذريون · العكبر · الكركم", "⚠️ واعدة", "PMID 41304647 · 42943329 · 41388841"],
        ["سنتيلا · قشر الرمان", "⚠️ حيوانية", "PMID 42772613 · 15298776"],
        ["المرّة · الكمادات", "⚠️ محدودة", "PMID 32971163 · WHO"],
        ["النيم · الزعتر · الشاي · الخزامى", "⚠️ مختبرية", "دراسات معملية"],
        ["زيت الكافور · زيت الزيتون", "✘ ممنوعة", "DailyMed"],
        ["العفص", "✘ لا دليل", "PubMed: صفر نتيجة"],
    ], [54 * mm, 38 * mm, 72 * mm]))

    f.append(PageBreak())

    f.append(P("الاختبار", "h2"))
    f.append(P("جرى الاختبار على ثلاث طبقات: التشغيل على الموديل الحيّ، وحالات خصومية (انفجار، نزيف، مستخدم يصرّ على الأعشاب)، ثم ١٧٩ اختبارًا آليًا بلا اتصال."))
    f.append(P("وأهم نتيجة جاءت من الطبقة الحيّة: رسالة المستخدم لم تكن تُرسل إلى النموذج إطلاقًا. المساعد كان يجيب على محادثة فارغة."))

    f.append(P("تحليل الأخطاء — اثنا عشر فشلًا موثّقًا", "h2"))
    f.append(data_table([
        ["الفشل", "كيف ظهر", "الإصلاح"],
        ["الإرشاد قبل الأسئلة", "خالف التجربة المقصودة", "تثبيت الترتيب"],
        ["حذف الطب القديم أحيانًا", "رد بلا قسم تقليدي", "قسم إلزامي"],
        ["الماء وحده كطب قديم", "ردود كُنشرة إسعاف", "اختيار حسب الإصابة"],
        ["تصنيف بلا تعليمات", "لا يستطيع التصرف", "توصية تنفيذية"],
        ["صيغة «إذا توفر»", "أبطلت النصح", "بوابة ترفضها"],
        ["خلط العفص بالرمان", "دليل لمادة خاطئة", "تحذير صريح"],
        ["القوابض تضيّق الأوعية", "تعليل خاطئ", "حُذف"],
        ["رسالة المستخدم لا تصل", "«لم تحدّد دوري»", "إضافة الدور + اختبار"],
        ["اسم موديل خاطئ", "رفض كل طلب", "تصحيح بعد سرد ٩٩"],
        ["معاملات مرفوضة", "max_tokens", "max_completion_tokens"],
        ["ردود فارغة", "التفكير استهلك الميزانية", "رفعها إلى ٦٠٠٠"],
    ], [44 * mm, 56 * mm, 64 * mm]))

    f.append(PageBreak())

    # ═══ ٤ الحدود ═══
    f.append(band("٤ · الحدود"))
    f.append(Spacer(1, 5 * mm))
    for t in [
        "الصورة لا تُثبت الخطورة. يقول مِيراث ذلك صراحةً في كل رد يحتوي صورة، ولا يحكم على جرح بأنه «بسيط» من صورة.",
        "معظم الممارسات التقليدية تفتقر إلى دليل سريري كافٍ. من ٢٣ مادة، ثلاث فقط تبلغ حكم «مثبتة» لإصابة محددة.",
        "لا تشخيص، ولا دواء، ولا جرعة — بما في ذلك المسكنات المتاحة دون وصفة.",
        "حالات الطوارئ مستثناة من الطبقة التقليدية كليًا.",
        "نسبة النصوص إلى ابن سينا والرازي تحمل تحفظات: الطبعات والترجمات تختلف، ولا تُذكر أرقام الصفحات دون طبعة محددة.",
        "قاعدة المعرفة محدودة ومُنسّقة يدويًا. المادة الغائبة عنها لا تُحكم.",
        "المشروع نموذج تعليمي، ولا يغني عن التقييم السريري.",
    ]:
        f.append(LI(t))

    f.append(Spacer(1, 6 * mm))

    # ═══ ٥ التطور ═══
    f.append(band("٥ · التطور المستقبلي"))
    f.append(Spacer(1, 5 * mm))
    for t in [
        "بحث حيّ في الأدبيات مع كل استعلام، لتمتد قاعدة الأدلة خارج ملف منسّق.",
        "العمل بلا إنترنت، لأن من يحتاج المساعد أكثر هم غالبًا من لا اتصال لهم.",
        "لغات إضافية بعد العربية والإنجليزية.",
        "توسيع القاعدة فقط حيث توجد دراسة قابلة للتحقق — العدد يتبع الدليل لا العكس.",
        "إرشاد لجودة الصورة، لأن صلاحية الصورة أكثر إخفاق عملي متكرر.",
    ]:
        f.append(LI(t))

    f.append(Spacer(1, 6 * mm))

    # ═══ ٦ الخاتمة ═══
    f.append(band("٦ · الخاتمة"))
    f.append(Spacer(1, 5 * mm))
    f.append(P("يُظهر مِيراث أن الطب التقليدي يمكن تقديمه بأمانة: توصية واضحة، مع دليلها وحدودها، وليس بديلًا عن الإسعاف الأولي أو الرعاية السريرية."))
    f.append(P("القيمة ليست في عدد المواد، بل في أن كل توصية تحمل مصدرها، وأن بوابات آلية تمنع الردّ غير الآمن من الوصول إلى من يحمل الجرح."))
    f.append(Spacer(1, 3 * mm))
    f.append(quote)

    f.append(PageBreak())

    # ═══ ٧ المراجع ═══
    f.append(band("٧ · المراجع"))
    f.append(Spacer(1, 5 * mm))
    refs = [
        "منظمة الصحة العالمية. Community First Aid Response. WHO.",
        "Cochrane Library (2015). Honey for acute and chronic wounds. PMID 25742878.",
        "Nutrients (2024). Honey Dressings in Chronic Wounds. PMID 39125335.",
        "Cureus (2026). Honey Dressing in Postoperative Wounds, Ulcers and Burns. PMID 42099328.",
        "J Burn Care Res (2024). Aloe Vera on Burn Injuries: Systematic Review and Meta-Analysis of RCTs. PMID 38605441.",
        "J Ethnopharmacol (2027). Centella Asiatica in Wound Healing: Systematic Review and Meta-Analysis. PMID 42772613.",
        "Plants (2025). Calendula Officinalis in Wound Healing. PMID 41304647.",
        "Int Wound J (2026). Manuka Honey in Wound Healing. PMID 42117760.",
        "J Tissue Viability (2026). Hypericum Perforatum for Diabetes-Related Wounds. PMID 42994168.",
        "Int J Mol Sci (2026). Azadirachta Indica (Neem) in Wound Healing. PMID 43027840.",
        "J Cosmet Dermatol (2025). Turmeric and Wound Healing. PMID 41388841.",
        "Dermatol Surg (2014). International clinical recommendations on scar management. PMID 25068543.",
        "Dermatol Surg (2020). Topical Scar Treatment Products: A Systematic Review. PMID 32932267.",
        "Biomater Adv (2023). Lavandula angustifolia nanoemulsion dressing for burn wounds. PMID 36921462.",
        "Pharmaceuticals (2026). Propolis vs chlorhexidine after third molar surgery. PMID 42943312.",
        "EMA/HMPC. EMA/164109/2019 — Myrrh.",
        "DailyMed. Eucalyptus Oil Label: «DO NOT APPLY TO WOUNDS OR DAMAGED SKIN».",
        "ابن سينا. القانون في الطب، باب حوابس السيلان (سياق تاريخي فقط).",
        "الرازي. الحاوي في الطب. دار إحياء التراث العربي، تحقيق هيثم خليفة الطعيمي.",
    ]
    for i, r in enumerate(refs, 1):
        f.append(Paragraph(ar("[%d]  %s" % (i, r)), ST["sm"]))

    doc.build(f)
    return out


if __name__ == "__main__":
    p = build(os.path.join(ROOT, "docs", "LLM_Mirath_AR.pdf"))
    print("built", p, os.path.getsize(p), "bytes")
