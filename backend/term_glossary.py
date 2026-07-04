"""
Fallback glossary of common Arabic medical terms.
Used when no AI API key is configured, so the app still works in demo mode,
and also used to enrich/validate AI output.
"""

MEDICAL_GLOSSARY = {
    "ارتفاع ضغط الدم": "زيادة ضغط الدم عن المعدل الطبيعي لفترة طويلة",
    "انخفاض ضغط الدم": "نقص ضغط الدم عن المعدل الطبيعي",
    "مضاعفات": "مشاكل صحية إضافية تحدث بسبب المرض",
    "الالتزام بالعلاج": "استخدام الدواء حسب تعليمات الطبيب بانتظام",
    "قصور كلوي": "ضعف في قدرة الكلى على أداء وظيفتها",
    "قصور قلبي": "ضعف في قدرة القلب على ضخ الدم بشكل كافٍ",
    "سكري": "ارتفاع مزمن في نسبة السكر بالدم",
    "التهاب": "استجابة الجسم لمحاربة عدوى أو إصابة، تسبب احمرارًا أو تورمًا",
    "مزمن": "مرض أو حالة تستمر لفترة طويلة",
    "حاد": "حالة تحدث بشكل مفاجئ وسريع",
    "خزعة": "أخذ عينة صغيرة من الجسم لفحصها في المختبر",
    "تحليل مخبري": "فحص عينة (دم أو بول مثلاً) لمعرفة حالة الجسم",
    "أشعة مقطعية": "تصوير طبي دقيق يعطي صورًا مفصلة لأعضاء الجسم",
    "الأعراض الجانبية": "تأثيرات غير مقصودة قد يسببها الدواء",
    "جرعة": "الكمية المحددة من الدواء التي يجب أخذها",
    "فحص دوري": "فحص طبي يُجرى بشكل منتظم للاطمئنان على الصحة",
    "تشخيص": "تحديد نوع المرض بناءً على الأعراض والفحوصات",
    "الانتكاسة": "عودة المرض أو تدهور الحالة بعد تحسن",
    "الوقاية": "إجراءات تُتخذ لتجنب حدوث المرض",
    "العامل الوراثي": "سبب مرتبط بالجينات المنتقلة من الوالدين",
}


def find_glossary_terms(text: str):
    """Return glossary entries whose term appears in the given text."""
    found = []
    for term, explanation in MEDICAL_GLOSSARY.items():
        if term in text:
            found.append({"term": term, "explanation": explanation})
    return found


def fallback_simplify(text: str) -> str:
    """
    Very basic rule-based simplification used only when no AI key is
    configured. Replaces known complex terms with plain-language phrasing.
    This keeps the app functional in offline/demo mode.
    """
    simplified = text
    for term, explanation in MEDICAL_GLOSSARY.items():
        if term in simplified:
            simplified = simplified.replace(term, explanation)
    return simplified
