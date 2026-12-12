# Contributing to Nalar

Thank you for your interest in contributing to **Nalar**—an open-source verified reasoning and adaptive learning workspace. Whether you are adding a new subject plugin, optimizing local Deep Learning pipelines, improving security guards, or refining the interactive frontend, your contributions are welcome.

---

## Architecture Principles

Before writing code, please keep Nalar's core design principles in mind:

1. **Plugin-First Modularity:** New academic domains (e.g., Physics, Circuit Analysis, SQL) and model providers belong inside `plugins/subjects/` and `plugins/providers/`, leaving `core/` clean and domain-agnostic.
2. **Resource-Aware Execution:** Nalar is designed to run smoothly on consumer laptops with ~8 GB system RAM and dedicated NVIDIA GPUs. Avoid introducing heavy background daemons (such as mandatory Docker containers or standalone database servers) when embedded equivalents (`SQLite`, `LanceDB`, `Pyodide`) suffice.
3. **Deterministic Verification:** Wherever possible, pair generative reasoning with deterministic verification (`SymPy`, `Tree-sitter` AST, or sandboxed execution) rather than trusting raw LLM outputs alone.
4. **Strict Data Hygiene:** Never commit datasets, model weights, `.env` files, or Kaggle API credentials.

---

## Local Development Setup

### 1. Fork & Clone
```bash
git clone [https://github.com/](https://github.com/)<your-username>/nalar.git
cd nalar