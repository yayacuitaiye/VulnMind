"""Shared representations used by the public VulnMind preview.

These types are adapted from the internal research prototype. Provider-specific
payloads and experiment metadata are intentionally excluded.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Sequence


@dataclass(frozen=True)
class StateEvent:
    """One security-relevant event in a USTP sequence."""

    event_type: str
    line: int
    detail: str
    variable: str = ""


@dataclass(frozen=True)
class CallPathNode:
    """One node in an interprocedural behavior-propagation path."""

    node_type: str
    name: str
    depth: int
    line: int = 0
    external_call_type: str = ""


@dataclass(frozen=True)
class EvidenceBundle:
    """Provider-neutral evidence delivered to the reasoning stages."""

    function_name: str
    source: str
    ustp: Sequence[StateEvent] = field(default_factory=tuple)
    call_path: Sequence[CallPathNode] = field(default_factory=tuple)
    retrieved_cases: Sequence[Mapping[str, Any]] = field(default_factory=tuple)
    contract_context: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class AgentDecision:
    """Normalized output shared between specialized agents."""

    label: str
    confidence: float
    rationale: str
    findings: Sequence[Mapping[str, Any]] = field(default_factory=tuple)
    metadata: Mapping[str, Any] = field(default_factory=dict)
