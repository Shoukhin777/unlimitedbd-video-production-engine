# Created and owned by Shoukhin.
import argparse,json,subprocess
from pathlib import Path
from core import run,assemble
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--ffmpeg");p.add_argument("--frames");p.add_argument("--output");p.add_argument("--audio");a=p.parse_args()
    try:
        d=json.loads(Path(a.input).read_text());opts=[a.ffmpeg,a.frames,a.output]
        if any(opts) and not all(opts):raise ValueError("all flags required")
        print(json.dumps(assemble(d,*opts,a.audio) if all(opts) else run(d),indent=2))
    except (ValueError,TypeError,KeyError,OSError,subprocess.SubprocessError):p.error("encode refused or failed")
if __name__=="__main__":main()
