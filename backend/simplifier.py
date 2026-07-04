"""
Core simplification logic.

If ANTHROPIC_API_KEY is configured, uses Claude to produce a high-quality
simplification + term explanations in Modern Standard Arabic.

If no API key is present, falls back to a rule-based glossary substitution
so the project remains runnable and demoable without any external service.
"""

import os
import json
import re

from dotenv import load_dotenv

load_dotenv()

from term_glossary import find_glossary_terms, fallback_simplify
from readability import complexity_score, score_label

REPORT_TYPE_HINTS = {
    "lab": "هذا النص من تحليل مخبري (فحص دم أو بول أو ما شابه).",
    "radiology": "هذا النص من تقرير أشعة.",
    "prescription": "هذا النص من وصفة أو تعليمات دوائية.",
    "general": "هذا نص طبي عام.",
}

SYSTEM_PROMPT = """أنت مساعد متخصص في تبسيط النصوص الطبية العربية لغير المختصين.
مهمتك:
1. أعد صياغة النص الطبي بلغة عربية فصحى بسيطة وواضحة، بدون تغيير المعنى الطبي، وبدون حذف معلومات مهمة.
2. حدد المصطلحات الطبية الصعبة الموجودة في النص الأصلي، واشرح كل مصطلح بجملة بسيطة جدًا.
3. لا تقدم نصيحة طبية جديدة ولا تشخيصًا؛ فقط بسّط ما هو موجود في النص.

أعد الإجابة بصيغة JSON فقط، بدون أي نص إضافي قبله أو بعده، بالشكل التالي بالضبط:
{
  "simplified_text": "النص المبسط هنا",
  "terms": [
    {"term": "المصطلح", "explanation": "الشرح البسيط"}
  ]
}
"""


def _try_ai_simplify(text: str, report_type: str):
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return None

    try:
        import anthropic
    except ImportError:
        return None

    hint = REPORT_TYPE_HINTS.get(report_type, REPORT_TYPE_HINTS["general"])
    user_prompt = f"{hint}\n\nالنص الطبي:\n{text}"

    try:
        client = anthropic.Anthropic(api_key=api_key)
        response = client.messages.create(
            model=os.environ.get("ANTHROPIC_MODEL", "claude-3-5-sonnet-latest"),
            max_tokens=1200,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": user_prompt}],
        )
        raw = "".join(
            block.text for block in response.content if block.type == "text"
        ).strip()

        # Strip accidental markdown fences
        raw = re.sub(r"^```json\s*|\s*```$", "", raw.strip())
        parsed = json.loads(raw)

        simplified_text = parsed.get("simplified_text", "").strip()
        terms = parsed.get("terms", [])
        if not simplified_text:
            return None
        return simplified_text, terms
    except Exception:
        return None


def simplify(text: str, report_type: str = "general"):
    text = text.strip()
    if not text:
        return {
            "simplified_text": "",
            "terms": [],
            "original_score": 0,
            "simplified_score": 0,
            "original_label": "—",
            "simplified_label": "—",
            "mode": "empty",
        }

    ai_result = _try_ai_simplify(text, report_type)

    if ai_result:
        simplified_text, terms = ai_result
        mode = "ai"
    else:
        simplified_text = fallback_simplify(text)
        terms = find_glossary_terms(text)
        mode = "fallback"

    original_score = complexity_score(text)
    simplified_score = complexity_score(simplified_text)

    return {
        "simplified_text": simplified_text,
        "terms": terms,
        "original_score": original_score,
        "simplified_score": simplified_score,
        "original_label": score_label(original_score),
        "simplified_label": score_label(simplified_score),
        "mode": mode,
    }
