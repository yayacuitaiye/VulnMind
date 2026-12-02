"""Provider-neutral orchestration contract for the VulnMind preview.

This module intentionally omits concrete model clients, prompts, parsers,
retrievers, and dataset adapters. It documents the real stage boundaries used
by the research prototype without exposing private runtime configuration.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Mapping, Protocol

from .models import AgentDecision, EvidenceBundle


class AgentBackend(Protocol):
    """Minimal interface implemented by each specialized reasoning agent."""

    def analyze(
        self,
        evidence: EvidenceBundle,
        prior: Mapping[str, AgentDecision],
    ) -> AgentDecision:
        """Return a normalized decision for one pipeline stage."""


EvidenceBuilder = Callable[[str, str], EvidenceBundle]


@dataclass(frozen=True)
class PipelineResult:
    function_name: str
    semantic: AgentDecision
    structural: AgentDecision
    arbitration: AgentDecision


class PipelinePreview:
    """Three-stage Semantic → Verification → Arbitration workflow."""

    def __init__(
        self,
        evidence_builder: EvidenceBuilder,
        semantic_agent: AgentBackend,
        structural_agent: AgentBackend,
        arbitration_agent: AgentBackend,
    ) -> None:
        self._build_evidence = evidence_builder
        self._semantic_agent = semantic_agent
        self._structural_agent = structural_agent
        self._arbitration_agent = arbitration_agent

    def audit_function(self, function_name: str, source: str) -> PipelineResult:
        """Run the public stage contract for a single Solidity function."""

        evidence = self._build_evidence(function_name, source)
        semantic = self._semantic_agent.analyze(evidence, prior={})
        structural = self._structural_agent.analyze(
            evidence,
            prior={"semantic": semantic},
        )
        arbitration = self._arbitration_agent.analyze(
            evidence,
            prior={
                "semantic": semantic,
                "structural": structural,
            },
        )
        return PipelineResult(
            function_name=function_name,
            semantic=semantic,
            structural=structural,
            arbitration=arbitration,
        )
