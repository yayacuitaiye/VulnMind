# Architecture preview

VulnMind combines source-code semantics with two complementary structural views.

```text
Solidity source
      │
      ├── function-level pre-filtering
      │
      ├── relevant-case retrieval
      │      ├── dense semantic score
      │      ├── USTP structural score
      │      └── CallPath propagation score
      │
      └── evidence bundle
             │
             ├── Semantic Agent
             ├── Structural Verification Agent
             └── Arbitration Agent
                        │
                        └── structured findings
```

## USTP view

The Unified State Transition Protocol (USTP) represents security-relevant events inside a function, including external calls, state reads and writes, validation checks, return-code handling, and reentrancy locks. For reentrancy analysis, the relative order of an external call and a state write is particularly important.

## CallPath view

CallPath represents how behavior propagates across functions. Its nodes distinguish the entry function, internal calls, external calls, and termination. This view complements USTP: USTP describes what happens, while CallPath describes where the behavior travels.

## Multi-agent reasoning

1. The **Semantic Agent** proposes vulnerability hypotheses from source semantics and retrieved cases.
2. The **Structural Verification Agent** checks those hypotheses against USTP and CallPath evidence.
3. The **Arbitration Agent** reconciles the two views and produces the final structured decision.

The preview code defines these boundaries without bundling any model-provider implementation.
