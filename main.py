"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """The light is on. Nobody is home. This is the fourth time this week and honestly we need to talk about the leftovers situation."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
