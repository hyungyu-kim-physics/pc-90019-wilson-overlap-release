"""Fast rational checks, standard library only."""
import sys,subprocess
from pathlib import Path
for name in ('scalar','young','symm'):
    subprocess.run([sys.executable,'-I',str(Path(__file__).resolve().parents[1]/'checks'/(name+'.py'))],check=True)
