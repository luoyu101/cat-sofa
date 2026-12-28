import os
from pathlib import Path
import shutil

# The cat insists it had nothing to do with the shredded sofa.
output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output.mkdir(parents=True, exist_ok=True)
shutil.copyfile(Path(__file__).with_name("cat.png"), output / "entry.png")
