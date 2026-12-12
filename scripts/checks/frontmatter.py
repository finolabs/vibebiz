"""Development alias for the shipped frontmatter parser.

The parser lives in `templates/workspace/frontmatter.py` (it ships with the
workspace command); this module loads that file so the checks keep importing
`frontmatter` by name.
"""

import importlib.util
import sys
from pathlib import Path

_SOURCE = Path(__file__).resolve().parents[2] / "templates" / "workspace" / "frontmatter.py"
_spec = importlib.util.spec_from_file_location(__name__, _SOURCE)
_module = importlib.util.module_from_spec(_spec)
sys.modules[__name__] = _module
_spec.loader.exec_module(_module)
