# VulnMind

**VulnMind: A Structure-Aware Multi-Agent Framework for Smart Contract Security Auditing**

This repository is a pre-release code preview accompanying the VulnMind research project. It exposes selected, source-derived components that illustrate the framework's architecture without publishing the complete experimental system before the paper's final release.

## Release status

> **Pre-release preview — not an end-to-end runnable artifact.**

The current snapshot is intended for method inspection. It includes representative data models, structure-aware similarity functions, and the multi-agent orchestration contract. Model-provider adapters, prompts, datasets, vector indexes, experiment configuration, and complete command-line entry points are intentionally withheld from this preview.

The complete reproducibility package is planned for release after the paper's publication process permits it.

## What is included

- USTP and CallPath data representations.
- Dynamic weighting for dense, USTP, and CallPath evidence.
- Structure-aware similarity functions for reentrancy-oriented evidence retrieval.
- Interfaces for Semantic, Structural Verification, and Arbitration agents.
- A provider-neutral orchestration skeleton showing information flow between stages.

## What is not included yet

- LLM credentials, provider endpoints, or model-specific adapters.
- Full system prompts and response parsers.
- Training/evaluation datasets and contract labels.
- Dense embedding models, rerankers, and vector databases.
- Batch runners, experiment configurations, and paper result reproduction scripts.

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/RELEASE_SCOPE.md](docs/RELEASE_SCOPE.md) for details.

## Repository layout

```text
src/vulnmind_preview/
├── models.py                 # Shared evidence and agent-result types
├── structural_similarity.py # USTP/CallPath similarity and fusion weights
└── pipeline.py               # Provider-neutral multi-agent orchestration
docs/
├── ARCHITECTURE.md
└── RELEASE_SCOPE.md
```

## Citation

If you refer to this repository before the paper's final bibliographic record is available, please cite the project by title:

```text
VulnMind: A Structure-Aware Multi-Agent Framework for Smart Contract Security Auditing.
Pre-release code preview, 2026.
```

The final citation entry will be added after acceptance/publication.

## Security and privacy

This preview contains no API keys, private endpoints, local machine paths, experiment logs, or proprietary model configuration. Please see [SECURITY.md](SECURITY.md) for reporting guidance.

## License status

No open-source license is granted for this pre-release snapshot. Public visibility does not grant permission to reproduce, modify, or redistribute the code. A release license will be selected for the complete artifact.
