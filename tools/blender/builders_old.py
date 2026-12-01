# Shim for the first-generation builder files, which lean on each other's helpers:  OLD=builders_meta.py  (env var) picks the file.
# Loads builders_words.py -> builders_subsurf.py -> builders_meta.py (helpers), then the chosen file, and exposes only ITS words.
import os, re
_SP = PIPE + "/"; _T = os.environ.get("OLD", "builders_words.py")
for _f in ("builders_words.py", "builders_subsurf.py", "builders_meta.py"):
    exec(open(_SP + _f, encoding="utf-8").read().split("BUILD = {k[2:]")[0])
_src = open(_SP + _T, encoding="utf-8").read().split("BUILD = {k[2:]")[0]
exec(_src)
BUILD = {n: globals()["b_" + n] for n in re.findall(r"^def b_([a-z0-9_]+)\(", _src, re.M)}
