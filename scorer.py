"""Heuristic-based prompt quality scorer."""

import re
from dataclasses import dataclass, field


VAGUE_WORDS = {
    "thing", "stuff", "good", "bad", "nice", "great", "some", "many",
    "various", "different", "certain", "several", "lot", "something",
    "anything", "everything", "somehow", "somewhat", "maybe", "perhaps",
    "probably", "possibly", "etc", "basically", "literally", "actually",
}

ACTION_VERBS = {
    "analyze", "create", "write", "generate", "explain", "summarize",
    "compare", "evaluate", "design", "implement", "develop", "build",
    "calculate", "extract", "identify", "classify", "translate", "convert",
    "review", "optimize", "fix", "debug", "refactor", "test", "document",
}

STRUCTURE_KEYWORDS = {
    "role": ["you are", "act as", "as an expert", "as a specialist", "as a"],
    "context": ["context", "background", "because", "since", "working on",
                "i am", "i need", "we are", "for a", "our team", "the project"],
    "output": ["output", "format", "result", "response", "provide", "return",
               "give me", "list", "table", "json", "markdown", "bullet",
               "numbered", "paragraph", "in the style of"],
    "examples": ["example", "e.g.", "such as", "like", "for instance", "sample"],
}


@dataclass
class PromptScore:
    clarity: float
    specificity: float
    completeness: float
    overall: float
    feedback: list = field(default_factory=list)
    grade: str = ""

    def __post_init__(self):
        self.grade = self._compute_grade()

    def _compute_grade(self) -> str:
        if self.overall >= 85:
            return "A"
        elif self.overall >= 70:
            return "B"
        elif self.overall >= 55:
            return "C"
        elif self.overall >= 40:
            return "D"
        return "F"


def score_prompt(prompt: str) -> PromptScore:
    text = prompt.strip()
    lower = text.lower()
    words = lower.split()
    word_count = len(words)
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    feedback = []

    # ── Clarity (0–100) ─────────────────────────────────────────────────────
    clarity = 100.0

    vague_hits = [w for w in words if w.strip(".,!?;:") in VAGUE_WORDS]
    vague_ratio = len(vague_hits) / max(word_count, 1)
    clarity -= vague_ratio * 50

    avg_sent_len = word_count / max(len(sentences), 1)
    if avg_sent_len > 35:
        clarity -= 20
        feedback.append("Sentences are too long — break them up for clarity.")
    elif word_count < 5:
        clarity -= 30
        feedback.append("Prompt is too brief to be clear.")

    if len(vague_hits) > 1:
        feedback.append(
            f"Vague words detected ({', '.join(set(vague_hits[:3]))}…) — be more precise."
        )

    clarity = max(0.0, min(100.0, clarity))

    # ── Specificity (0–100) ──────────────────────────────────────────────────
    specificity = 40.0

    if re.search(r"\d+", text):
        specificity += 15  # has numbers / quantities

    action_count = sum(1 for w in words if w.strip(".,!?;:") in ACTION_VERBS)
    specificity += min(action_count * 12, 25)

    if word_count >= 25:
        specificity += 10
    elif word_count < 10:
        specificity -= 20
        feedback.append("Add more detail — the prompt is too short.")

    if any(kw in lower for kw in STRUCTURE_KEYWORDS["examples"]):
        specificity += 10

    specificity = max(0.0, min(100.0, specificity))

    # ── Completeness (0–100) ─────────────────────────────────────────────────
    completeness = 20.0
    checks = {
        "role": any(kw in lower for kw in STRUCTURE_KEYWORDS["role"]),
        "context": any(kw in lower for kw in STRUCTURE_KEYWORDS["context"]),
        "output": any(kw in lower for kw in STRUCTURE_KEYWORDS["output"]),
        "examples": any(kw in lower for kw in STRUCTURE_KEYWORDS["examples"]),
    }

    completeness += checks["role"] * 25
    completeness += checks["context"] * 25
    completeness += checks["output"] * 20
    completeness += checks["examples"] * 10

    if not checks["role"]:
        feedback.append("No role defined — try 'You are an expert in…'")
    if not checks["context"]:
        feedback.append("Missing context — explain the situation or goal.")
    if not checks["output"]:
        feedback.append("No output format specified — mention format, length, or style.")

    completeness = max(0.0, min(100.0, completeness))

    # ── Overall ──────────────────────────────────────────────────────────────
    overall = clarity * 0.35 + specificity * 0.35 + completeness * 0.30

    return PromptScore(
        clarity=round(clarity, 1),
        specificity=round(specificity, 1),
        completeness=round(completeness, 1),
        overall=round(overall, 1),
        feedback=feedback,
    )
