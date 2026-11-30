"""Answer from retrieved evidence, abstaining before any unsupported generation."""

from __future__ import annotations

import logging
import re
from collections.abc import Callable
from dataclasses import replace
from typing import TYPE_CHECKING

from assistant_core.errors import InvalidRequest, ProviderError
from assistant_core.guard import PRIVATE_REPLY, is_private_request
from assistant_core.models import Intent, Source
from assistant_core.rag.types import RagResult

if TYPE_CHECKING:
    from assistant_core.llm import LLM
    from assistant_core.rag.index import Index

log = logging.getLogger("assistant_core.rag")
ESCALATE_MSG = (
    "I'm not confident I can answer that from the official documents. "
    "Please contact the Training Office (room I.101) or ask your academic advisor."
)


def _clarify_thesis_eligibility(question: str, title: str, text: str) -> str | None:
    """Compare stated credits with a retrieved thesis rule without adding new rules."""
    if "thesis" not in question.casefold() or "thesis" not in f"{title} {text}".casefold():
        return None

    submitted_matches = re.findall(
        r"(?<![\w.,])(?P<credits>[+-]?\d+(?:\.\d+)?)(?![\w.,])\s+(?:accumulated\s+)?credits?\b",
        question,
        re.IGNORECASE,
    )
    rule_match = re.search(
        r"at least (?P<minimum>\d+) accumulated credits and a cumulative GPA of at least "
        r"(?P<gpa>\d+(?:\.\d+)?)",
        text,
        re.IGNORECASE,
    )
    if len(submitted_matches) != 1 or not submitted_matches[0].isdecimal() or rule_match is None:
        return None

    submitted = int(submitted_matches[0])
    minimum = int(rule_match.group("minimum"))
    gpa = rule_match.group("gpa")
    if submitted < minimum:
        return (
            f"No. {submitted} credits are insufficient for thesis registration. "
            f"You need at least {minimum} accumulated credits and a cumulative GPA of at least {gpa}."
        )
    return (
        f"{submitted} credits meet the credit minimum for thesis registration, but eligibility also requires "
        f"a cumulative GPA of at least {gpa}."
    )


class RagAnswerer:
    """Return internal metadata; tool_runner must validate arguments before execution."""

    def __init__(
        self,
        index: Index,
        llm: LLM | None = None,
        min_score: float = 2.0,
        k: int = 3,
        prompt_version: str = "answer_v1",
        retries: int = 1,
        tool_runner: Callable[[str], str | None] | None = None,
    ):
        self.index, self.llm, self.min_score, self.k = index, llm, min_score, k
        self.prompt_version, self.retries, self.tool_runner = prompt_version, retries, tool_runner

    def answer(self, question: str) -> RagResult:
        if is_private_request(question):
            return RagResult(answer=PRIVATE_REPLY, intent=Intent.UNKNOWN, path="abstain", confidence=0.0)
        hits = self.index.search(question, self.k)
        if not hits or hits[0].score < self.min_score:
            return RagResult(
                answer=ESCALATE_MSG, intent=Intent.UNKNOWN, path="abstain", escalate=True, confidence=0.0,
            )
        top = hits[0].chunk
        clarification = _clarify_thesis_eligibility(question, top.title, top.text)
        fallback = RagResult(
            answer=clarification or f"{top.title}: {top.text}", intent=Intent.RULE,
            sources=(Source(id=top.id, title=top.title),), path="retrieval",
        )
        if self.llm is None:
            return fallback

        # Keep privacy, abstain and retrieval usable before the Part D dependency merges.
        from assistant_core.llm import build_prompt, parse_draft

        sources = {hit.chunk.id: Source(id=hit.chunk.id, title=hit.chunk.title) for hit in hits}
        try:
            prompt = build_prompt(question, hits, self.prompt_version)
        except ProviderError:
            log.warning("prompt unavailable; using retrieval fallback")
            return replace(fallback, degraded=True)

        for attempt in range(self.retries + 1):
            try:
                raw = self.llm.complete(prompt)
                if self.tool_runner is not None:
                    try:
                        result = self.tool_runner(raw)
                    except InvalidRequest as exc:
                        return RagResult(answer=str(exc), intent=Intent.FEE, path="tool", degraded=True)
                    if result is not None:
                        return RagResult(answer=result, intent=Intent.FEE, path="tool")
                draft = parse_draft(raw, set(sources))
                if draft.abstain:
                    return RagResult(
                        answer=ESCALATE_MSG, intent=Intent.UNKNOWN, path="abstain",
                        escalate=True, confidence=draft.confidence,
                    )
                result = RagResult(
                    answer=draft.answer, intent=Intent.RULE,
                    sources=tuple(sources[source_id] for source_id in draft.source_ids),
                    path="llm", confidence=draft.confidence,
                )
                if clarification is not None and top.id in draft.source_ids:
                    return replace(result, answer=clarification)
                return result
            except ProviderError:
                log.warning("llm attempt %d failed", attempt + 1)
        return replace(fallback, degraded=True)
