# Gitforce Demo Repo

A tiny Python greeting library used to demonstrate the **Gitforce autonomous
engineering agent**:

1. An issue is filed describing a small change.
2. Gitforce clones the repo, analyzes it, plans the change, implements it,
   runs the tests in an isolated sandbox, security-scans it, reviews it, and
   opens a pull request.

## Usage

```bash
pip install -e ".[dev]"
pytest
```