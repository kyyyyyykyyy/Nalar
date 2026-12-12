# Security Policy

## Supported Versions

Nalar is actively developed as an open-source verified reasoning and adaptive learning workspace. Security updates are applied to the active development branch:

| Version | Supported | Status |
| :--- | :--- | :--- |
| `0.1.x` (main) | Yes | Active Development |

---

## Security-by-Design Architecture

Because Nalar processes user-uploaded source code, mathematical expressions, academic PDFs, and external model/dataset APIs, the system enforces five defensive layers:

### 1. Client-Side WebAssembly Code Sandbox (`Pyodide`)
* User-submitted or model-generated Python snippets are **not** executed via `exec()`, `eval()`, or host `subprocess` calls on the FastAPI backend.
* Dynamic code execution runs inside the user's browser via a dedicated **Pyodide (WebAssembly)** Web Worker (`frontend/public/pyodide_worker.js`), isolating execution from the host filesystem and OS network stack.

### 2. Local PII & Secret Redaction (`core/sanitizer.py`)
* Before any code snippet, formula, or document excerpt leaves the local machine to an external reasoning provider (Model 2), the local sanitizer scans and masks high-risk patterns including API tokens, passwords, private keys, email addresses, and student/personal identifiers.

### 3. File Upload Validation & Sanitization (`core/file_guard.py`)
* Uploaded files are validated using **file magic bytes** rather than relying solely on filename extensions.
* Strict file size limits are enforced prior to parsing.
* PDF documents are parsed for plain text and structural layout via `PyMuPDF` without executing embedded JavaScript or external URI actions.

### 4. Tamper-Evident Audit & Mistake Logs (`core/audit_logger.py`)
* Corrections stored in the episodic **Mistake Memory** (`LanceDB`) and diagnostic evaluation records (`SQLite`) are chained using **SHA-256 cryptographic hashes** to help detect unauthorized record modification or feedback poisoning.

### 5. Credential & Dataset API Hygiene (`ml_lab/download_kaggle.py`)
* API credentials (`KAGGLE_USERNAME`, `KAGGLE_KEY`, and cloud LLM provider keys) are loaded strictly from local environment variables (`.env`) or user-level config directories (`~/.kaggle/kaggle.json`) and are excluded from version control via `.gitignore`.
* Contributors and users must keep API keys out of pull requests, issues, or test fixtures.

---

## Reporting a Vulnerability

If you discover a security vulnerability—such as a sandbox escape, PII sanitizer bypass, path traversal in file uploads, or hash-chain integrity flaw—please report it responsibly:

1. **Do not** open a public GitHub issue containing exploit payloads.
2. Contact the maintainers privately via GitHub Security Advisories (**Security** tab $\rightarrow$ **Report a vulnerability**) or direct maintainer contact listed in the repository profile.
3. Include:
   * A clear description of the affected module (e.g., `core/file_guard.py` or `core/sanitizer.py`).
   * Step-by-step reproduction instructions or a minimal proof-of-concept.
   * Potential impact assessment.

We aim to acknowledge vulnerability reports within **72 hours** and coordinate a patch prior to public disclosure.