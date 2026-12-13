"""
Compatibility patch for did_multiplegt_dyn 0.0.9 with polars 0.20.31.

In this version combination, .is_nan() / .is_not_nan() / .fill_nan() fail on
columns with a Null dtype. This script casts those columns to Float64 first.
It edits the installed package file in place, so run it once after
`pip install -r requirements.txt`.
"""
import importlib.util
from pathlib import Path

spec = importlib.util.find_spec("did_multiplegt_dyn")
if spec is None:
    raise SystemExit("did_multiplegt_dyn is not installed.")

core = Path(spec.origin).parent / "did_multiplegt_dyn_core.py"
content = core.read_text()

if ".cast(pl.Float64).is_nan()" in content:
    print("Already patched:", core)
else:
    for call in [".is_nan()", ".is_not_nan()", ".fill_nan("]:
        content = content.replace(call, ".cast(pl.Float64)" + call)
    core.write_text(content)
    print("Patched:", core)
