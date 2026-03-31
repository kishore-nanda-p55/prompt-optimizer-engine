"""Core prompt improvement logic — supports Anthropic, Gemini, and Groq."""

import anthropic

SYSTEM_PROMPT = """\
You are a world-class prompt engineer.
Your job is to transform a vague or weak user prompt into a structured,
highly effective prompt that gets better results from any AI model.

Rewrite the prompt using EXACTLY this format (keep the headers):

## Role
[Assign a clear, specific expert role for the AI to adopt]

## Task
[State the main task in precise, action-oriented language]

## Constraints
- [Bullet point each constraint, rule, or requirement]
- [Include tone, audience, language, scope, etc. where relevant]

## Output Format
[Describe exactly what the output should look like: structure, length, style, examples if helpful]

Rules:
- Stay true to the original intent — do not change what the user wants.
- Be specific and unambiguous.
- Return ONLY the rewritten prompt. No commentary, no preamble.
"""

USER_MSG = "Improve this prompt:\n\n{prompt}"


# ── Anthropic / Claude ────────────────────────────────────────────────────────

def improve_with_claude(raw_prompt: str, api_key: str, model: str) -> str:
    client = anthropic.Anthropic(api_key=api_key)
    with client.messages.stream(
        model=model,
        max_tokens=1024,
        thinking={"type": "adaptive"},
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": USER_MSG.format(prompt=raw_prompt)}],
    ) as stream:
        final = stream.get_final_message()
    text_parts = [b.text for b in final.content if b.type == "text"]
    return "\n".join(text_parts).strip()


# ── Google Gemini ─────────────────────────────────────────────────────────────

def improve_with_gemini(raw_prompt: str, api_key: str, model: str) -> str:
    try:
        import google.generativeai as genai
    except ImportError:
        raise ImportError("Run: pip install google-generativeai")

    genai.configure(api_key=api_key)
    gemini = genai.GenerativeModel(
        model_name=model,
        system_instruction=SYSTEM_PROMPT,
    )
    response = gemini.generate_content(USER_MSG.format(prompt=raw_prompt))
    return response.text.strip()


# ── Groq ──────────────────────────────────────────────────────────────────────

def improve_with_groq(raw_prompt: str, api_key: str, model: str) -> str:
    try:
        from groq import Groq
    except ImportError:
        raise ImportError("Run: pip install groq")

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=model,
        max_tokens=1024,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": USER_MSG.format(prompt=raw_prompt)},
        ],
    )
    return response.choices[0].message.content.strip()


# ── Unified entry point ───────────────────────────────────────────────────────

def improve_prompt(raw_prompt: str, api_key: str, model: str, provider: str = "Anthropic (Claude)") -> str:
    """
    Improve `raw_prompt` using the selected provider.

    Args:
        raw_prompt: The original user prompt.
        api_key:    API key for the selected provider.
        model:      Model ID string.
        provider:   One of 'Anthropic (Claude)', 'Google Gemini', 'Groq'.

    Returns:
        The improved prompt as a string.
    """
    if provider == "Anthropic (Claude)":
        return improve_with_claude(raw_prompt, api_key, model)
    elif provider == "Google Gemini":
        return improve_with_gemini(raw_prompt, api_key, model)
    elif provider == "Groq":
        return improve_with_groq(raw_prompt, api_key, model)
    else:
        raise ValueError(f"Unknown provider: {provider}")
