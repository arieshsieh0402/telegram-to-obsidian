import os
import re
import json

import google.generativeai as genai

_model = None


def get_model():
    global _model
    if _model is None:
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        _model = genai.GenerativeModel("gemini-2.5-flash")
    return _model


def _parse_json(text: str) -> dict:
    """Parse JSON from Gemini response, handling markdown code blocks."""
    text = text.strip()
    # Strip markdown code block if present
    match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    if match:
        text = match.group(1)
    return json.loads(text)


def summarize(title: str, text: str, existing_tags: list[str]) -> dict:
    """Generate summary and tags using Gemini."""
    model = get_model()

    tags_hint = ", ".join(existing_tags) if existing_tags else "（目前無既有標籤）"

    prompt = f"""你是一個知識管理助理，請分析以下文章並用繁體中文輸出結果。

文章標題：{title}

文章內容：
{text}

請輸出 JSON 格式（不要加 markdown code block），包含以下欄位：
{{
  "title": "文章標題（繁體中文，若原文是英文則翻譯）",
  "summary": "## 重點摘要\\n- 重點一\\n- 重點二\\n- 重點三\\n\\n## 一句話總結\\n總結內容",
  "tags": ["tag1", "tag2"]
}}

標籤規則：
- 現有標籤庫：{tags_hint}
- 優先從現有標籤中選擇符合的
- 只在沒有對應的既有標籤時才新增新標籤
- 標籤數量：3–6 個
- 標籤用中文或英文皆可，維持與現有標籤一致的風格
"""

    response = model.generate_content(prompt)
    return _parse_json(response.text)
