"""Question: Why use a virtual environment and a dependency file?

Solution: A virtual environment isolates a project's installed packages
from other projects. A dependency file records what is needed to reproduce
the environment.

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Explanation: Separate environments reduce version conflicts. For
reliable deployments, projects should document and appropriately pin
dependencies according to their packaging approach.

Why useful: Reproducible environments make development, collaboration,
and deployment more dependable.
"""
