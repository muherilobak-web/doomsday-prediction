# Writes one doomsday prediction line to entry.txt in the output directory.
import os
from pathlib import Path

LINE = "The world ends February 29, 2028, when the calendar repossesses its extra day."

output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
os.chmod(output_dir / "entry.txt", 0o644)
