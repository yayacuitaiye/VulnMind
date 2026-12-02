# Pre-release scope

This snapshot contains a selected subset of the research prototype. It is deliberately incomplete and is not presented as a reproducibility artifact.

## Included now

- Core typed representations for state events, call-chain nodes, evidence bundles, and agent outputs.
- Dynamic retrieval weights based on propagation depth.
- USTP sequence similarity with event-type, order, pattern, and length components.
- CallPath similarity based on node types, sequence order, and propagation depth.
- Provider-neutral orchestration interfaces for the three-agent workflow.

## Withheld until the complete release

- Full prompts and parsing rules.
- Provider clients, model names, endpoints, and credentials.
- Function-level database construction.
- Dense encoders, rerankers, and stored vector indexes.
- Datasets, labels, cached sessions, and audit reports.
- Evaluation and ablation runners.
- Complete environment and dependency lock files.

These omissions protect unpublished implementation details and prevent accidental disclosure of credentials, local infrastructure, or evaluation data. They are not placeholders for fabricated results.
