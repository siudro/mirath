/* i18n.js — Mirath interface translation.
   English is the default; Arabic is secondary. Choice persists per browser.
   Every visible string in the UI resolves through here. */

const I18N = {
  en: {
    "app.title": "Mirath — Safe Wound Care",
    "brand.name": "Mirath",
    "brand.tagline": "Safe wound-care advisor",

    "greet.1": "Hello. I am Mirath — I help you care for a wound, step by step.",
    "greet.2": "Tell me what happened, or upload a photo of the wound.",

    "trace.title": "Mirath is working",
    "trace.foot": "Every step is checked before it reaches you.",

    "history.title": "Chat history",
    "history.empty": "No saved conversations yet. Start a chat, then press the save button.",
    "history.delete": "Delete conversation",
    "history.confirm": "Delete permanently",
    "history.cancel": "Cancel",
    "history.deleted": "Conversation deleted.",
    "history.saved": "Saved to history.",
    "history.opened": "Conversation opened.",
    "history.nothing": "Nothing to save yet.",

    "workflow.title": "How Mirath works",

    "checklist.title": "Mirath's checklist",
    "checklist.note": "These are not advice rules but an automated barrier. Every reply passes through here before it reaches you.",
    "checklist.unavailable": "Checklist unavailable",
    "checklist.unavailableNote": "The verification file is missing.",

    "settings.title": "Settings",
    "settings.model": "1 — Agent model",
    "settings.model.note": "The key is set on the server via the <code>OPENAI_API_KEY</code> environment variable. It is never stored in the browser or the code.",
    "settings.appearance": "2 — Appearance",
    "settings.appearance.note": "Saved in this browser only. It does not change anything in the conversation.",
    "settings.language": "3 — Language",
    "settings.language.note": "Applies to the whole interface, including the live progress panel. The assistant replies in whichever language you write in.",
    "settings.connection": "4 — Connection",
    "settings.test": "Test connection",
    "settings.testing": "Checking…",
    "settings.key.ok": "The key is configured on the server.",
    "settings.key.missing": "No key on the server — set OPENAI_API_KEY.",

    "theme.forest": "Night green",
    "theme.dusk": "Soft violet",
    "theme.ocean": "Deep ocean",
    "theme.sand": "Warm sand",
    "theme.plum": "Plum",

    "composer.placeholder": "Describe what happened…",
    "composer.photo": "Attach a photo",
    "composer.camera": "Take a photo",
    "composer.send": "Send",
    "composer.foot": "Mirath is a first-aid helper, not a doctor. It does not diagnose or prescribe.",

    "image.only": "Please attach an image file.",
    "image.tooLarge": "That image is too large. The limit is 8 MB.",
    "image.alt": "Attached photo",

    "error.retry": "No reply arrived. Please try again.",
    "error.server": "Cannot reach the server. Check that it is running, then reload.",

    "notice.noKey": "<strong>No API key.</strong> Set <code>OPENAI_API_KEY</code> on the server, then restart.",
    "notice.unsafe": "<strong>Note:</strong> Mirath is a first-aid helper, not a doctor. It does not diagnose or prescribe. For heavy bleeding or a blast injury, go to a doctor or call emergency services now.",

    "theme.changed": "Theme changed: ",
    "lang.changed": "Language: English",

    "workflow.you": "You",
    "workflow.input": "Text + photo",
    "workflow.triage": "Triage",
    "workflow.kb": "Evidence base",
    "workflow.web": "Literature",
    "workflow.writer": "Writer",
    "workflow.verifier": "Verifier",
    "workflow.gates": "Safety gates",
    "workflow.image": "Remedy image",
    "workflow.reply": "Reply",
    "workflow.legend1": "Agent path",
    "workflow.legend2": "The verifier can object to the writer",
    "workflow.legend3": "Severity is checked before anything else",
  },

  ar: {
    "app.title": "مِيراث — مساعد العناية الآمنة بالجروح",
    "brand.name": "مِيراث",
    "brand.tagline": "مساعد العناية الآمنة بالجروح",

    "greet.1": "سلامتك. أنا مِيراث — أساعدك في العناية بالجرح خطوة بخطوة.",
    "greet.2": "اكتب لي ما حدث، أو ارفع صورة للجرح.",

    "trace.title": "مِيراث يعمل الآن",
    "trace.foot": "كل خطوة مفحوصة قبل أن تصل إليك.",

    "history.title": "سجل المحادثات",
    "history.empty": "لا محادثات محفوظة بعد. ابدأ محادثة، ثم اضغط زر الحفظ.",
    "history.delete": "حذف المحادثة",
    "history.confirm": "حذف نهائي",
    "history.cancel": "إلغاء",
    "history.deleted": "حُذفت المحادثة.",
    "history.saved": "تم الحفظ في السجل.",
    "history.opened": "فُتحت المحادثة.",
    "history.nothing": "لا يوجد شيء لتحفظه بعد.",

    "workflow.title": "كيف يعمل مِيراث",

    "checklist.title": "قائمة التحقق في مِيراث",
    "checklist.note": "هذه ليست قواعد نصائح بل حاجز آلي. كل رد يمرّ من هنا قبل وصوله إليك.",
    "checklist.unavailable": "القائمة غير متاحة",
    "checklist.unavailableNote": "ملف التحقق مفقود.",

    "settings.title": "الإعدادات",
    "settings.model": "١ — موديل الوكيل",
    "settings.model.note": "المفتاح يُضبط على الخادم عبر متغير البيئة <code>OPENAI_API_KEY</code>. لا يُخزَّن في المتصفح ولا في الكود.",
    "settings.appearance": "٢ — المظهر",
    "settings.appearance.note": "يُحفظ في متصفحك فقط. لا يغيّر شيئًا في المحادثة.",
    "settings.language": "٣ — اللغة",
    "settings.language.note": "تُطبَّق على الواجهة كلها، بما فيها لوحة التقدّم. والمساعد يردّ باللغة التي تكتب بها.",
    "settings.connection": "٤ — حالة الاتصال",
    "settings.test": "اختبار الاتصال",
    "settings.testing": "جارٍ الفحص…",
    "settings.key.ok": "المفتاح مضبوط على الخادم.",
    "settings.key.missing": "لا يوجد مفتاح على الخادم — اضبط OPENAI_API_KEY.",

    "theme.forest": "أخضر ليلي",
    "theme.dusk": "بنفسجي هادئ",
    "theme.ocean": "أزرق بحري",
    "theme.sand": "رملي فاتح",
    "theme.plum": "عنابي",

    "composer.placeholder": "اكتب ما حدث…",
    "composer.photo": "إرفاق صورة",
    "composer.camera": "التقاط صورة بالكاميرا",
    "composer.send": "إرسال",
    "composer.foot": "مِيراث مساعد أولي، وليس طبيبًا. لا يشخّص ولا يصف دواءً.",

    "image.only": "أرفق صورة فقط.",
    "image.tooLarge": "حجم الصورة كبير. الحد ٨ ميغابايت.",
    "image.alt": "صورة مرفقة",

    "error.retry": "لم يصل رد. أعد المحاولة.",
    "error.server": "لا أستطيع الوصول للخادم. تأكد أن الخادم يعمل ثم أعد تحميل الصفحة.",

    "notice.noKey": "<strong>لا يوجد مفتاح API.</strong> اضبط <code>OPENAI_API_KEY</code> على الخادم ثم أعد التشغيل.",
    "notice.unsafe": "<strong>تنبيه:</strong> مِيراث مساعد أولي وليس طبيبًا. لا يشخّص ولا يصف دواءً. في النزيف الشديد أو إصابة الانفجار — اذهب للطبيب أو اطلب إسعافًا فورًا.",

    "theme.changed": "غُيّر المظهر: ",
    "lang.changed": "اللغة: العربية",

    "workflow.you": "المستخدم",
    "workflow.input": "صورة + نص",
    "workflow.triage": "فرز الخطورة",
    "workflow.kb": "قاعدة الأدلة",
    "workflow.web": "بحث علمي",
    "workflow.writer": "كاتب",
    "workflow.verifier": "مدقق",
    "workflow.gates": "قائمة التحقق",
    "workflow.image": "صورة المادة",
    "workflow.reply": "الرد",
    "workflow.legend1": "مسار الوكيل",
    "workflow.legend2": "المدقق يستطيع اعتراض الكاتب",
    "workflow.legend3": "الخطورة تُفرز قبل أي شيء",
  },
};

const I18N_LANGS = ["en", "ar"];
const I18N_DEFAULT = "en";

if (typeof module !== "undefined" && module.exports) {
  module.exports = { I18N, I18N_LANGS, I18N_DEFAULT };
}
