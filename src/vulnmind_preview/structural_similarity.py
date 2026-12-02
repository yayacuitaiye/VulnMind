"""Structure-aware retrieval scores used by the VulnMind preview.

The functions in this module are source-derived from the SWC-107 prototype.
Dense encoders, vector stores, and rerankers are outside the preview boundary.
"""

from __future__ import annotations

import re
from typing import Iterable, Sequence


EXTERNAL_CALL_EVENTS = {
    "EC_CALL",
    "EC_DELEGATECALL",
    "EC_SEND",
    "EC_TRANSFER",
}
STATE_EVENTS = {"STATE_READ", "STATE_WRITE"}
LOCK_EVENTS = {"LOCK_ENTER", "LOCK_EXIT"}


def dynamic_retrieval_weights(call_path: str) -> tuple[float, float, float]:
    """Return dense, USTP, and CallPath weights for a query.

    Short paths emphasize local state-transition evidence. Longer propagation
    paths assign more weight to interprocedural structure.
    """

    if not call_path or call_path == "(empty)":
        return 0.60, 0.20, 0.20

    path_length = len([node for node in call_path.split("→") if node.strip()])
    if path_length <= 2:
        return 0.50, 0.30, 0.20
    if path_length <= 4:
        return 0.40, 0.30, 0.30
    return 0.25, 0.35, 0.40


def fuse_scores(
    dense_score: float,
    ustp_score: float,
    call_path_score: float,
    call_path: str,
) -> float:
    """Fuse the three evidence views using depth-aware weights."""

    dense_w, ustp_w, path_w = dynamic_retrieval_weights(call_path)
    score = dense_w * dense_score + ustp_w * ustp_score + path_w * call_path_score
    return max(0.0, min(float(score), 1.0))


def parse_ustp_sequence(value: str | Iterable[str]) -> list[str]:
    """Normalize a serialized USTP sequence into event names."""

    if not value:
        return []
    if not isinstance(value, str):
        return [str(item).strip() for item in value if str(item).strip()]

    known = EXTERNAL_CALL_EVENTS | STATE_EVENTS | LOCK_EVENTS | {
        "RC",
        "CH_REQUIRE",
        "CH_IF",
        "CH_ASSERT",
        "INTERNAL_CALL",
    }
    tokens = re.findall(r"[A-Z][A-Z0-9_]+", value.upper())
    return [token for token in tokens if token in known]


def _lcs_ratio(left: Sequence[str], right: Sequence[str]) -> float:
    if not left or not right:
        return 0.0

    previous = [0] * (len(right) + 1)
    for left_item in left:
        current = [0]
        for index, right_item in enumerate(right, start=1):
            if left_item == right_item:
                current.append(previous[index - 1] + 1)
            else:
                current.append(max(previous[index], current[-1]))
        previous = current
    return previous[-1] / max(len(left), len(right))


def _event_set_match(
    query: set[str],
    candidate: set[str],
    event_family: set[str],
) -> float:
    query_family = query & event_family
    candidate_family = candidate & event_family
    denominator = max(len(query_family), len(candidate_family), 1)
    return len(query_family & candidate_family) / denominator


def _reentrancy_pattern(events: Sequence[str]) -> str:
    external_position = next(
        (index for index, item in enumerate(events) if item in EXTERNAL_CALL_EVENTS),
        -1,
    )
    write_position = next(
        (index for index, item in enumerate(events) if item == "STATE_WRITE"),
        -1,
    )

    if "LOCK_ENTER" in events:
        return "LOCK_PROTECTED"
    if external_position >= 0 and write_position > external_position:
        return "STATE_WRITE_AFTER_EXTERNAL_CALL"
    if external_position >= 0 and 0 <= write_position < external_position:
        return "CHECKS_EFFECTS_INTERACTIONS"
    return "UNKNOWN"


def ustp_similarity(query_ustp: str, candidate_ustp: str) -> float:
    """Compare event types, order, reentrancy pattern, and sequence length."""

    query_events = parse_ustp_sequence(query_ustp)
    candidate_events = parse_ustp_sequence(candidate_ustp)
    if not query_events or not candidate_events:
        return 0.0

    query_set = set(query_events)
    candidate_set = set(candidate_events)
    type_score = sum(
        _event_set_match(query_set, candidate_set, family)
        for family in (EXTERNAL_CALL_EVENTS, STATE_EVENTS, LOCK_EVENTS)
    ) / 3.0
    sequence_score = _lcs_ratio(query_events, candidate_events)
    pattern_score = float(
        _reentrancy_pattern(query_events) == _reentrancy_pattern(candidate_events)
    )

    maximum_length = max(len(query_events), len(candidate_events))
    length_delta = abs(len(query_events) - len(candidate_events))
    length_score = 1.0 - (length_delta / maximum_length)

    score = 0.35 * type_score + 0.35 * sequence_score + 0.15 * pattern_score
    score *= 0.85 + 0.15 * length_score
    return max(0.0, min(score, 1.0))


def _node_type(node: str) -> str:
    value = node.strip()
    return value.partition("(")[0].strip().upper()


def call_path_similarity(query_path: str, candidate_path: str) -> float:
    """Compare propagation structure while ignoring function identifiers."""

    if not query_path or not candidate_path:
        return 0.0

    query_types = [_node_type(node) for node in query_path.split("→") if node.strip()]
    candidate_types = [
        _node_type(node) for node in candidate_path.split("→") if node.strip()
    ]
    if not query_types or not candidate_types:
        return 0.0

    key_types = {"FUNC", "CALL", "EXT_CALL", "EXT_SEND", "EXT_TRANSFER", "END"}
    query_key = set(query_types) & key_types
    candidate_key = set(candidate_types) & key_types
    node_score = len(query_key & candidate_key) / max(
        len(query_key), len(candidate_key), 1
    )
    sequence_score = _lcs_ratio(query_types, candidate_types)

    query_depth = sum(item == "CALL" for item in query_types)
    candidate_depth = sum(item == "CALL" for item in candidate_types)
    depth_score = 1.0 - (
        abs(query_depth - candidate_depth) / max(query_depth, candidate_depth, 1)
    )

    score = 0.40 * node_score + 0.40 * sequence_score + 0.20 * depth_score
    return max(0.0, min(score, 1.0))
