# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import subprocess,tempfile,os
def run(d):
    n=num(d["frames"],1,600);fps=num(d["fps"],12,60);w=num(d["width"],64,1920);h=num(d["height"],64,1080)
    if w%2 or h%2:raise ValueError("even dimensions required")
    return {"frames":n,"fps":fps,"width":w,"height":h,"duration_seconds":n/fps}
def assemble(d,ffmpeg,frames,output,audio=None):
    p=run(d);exe=Path(ffmpeg).resolve(strict=True);root=Path(frames).resolve(strict=True);out=Path(output)
    if exe.name.lower() not in ("ffmpeg","ffmpeg.exe") or not exe.is_file() or out.suffix.lower()!=".mp4" or out.exists() or out.is_symlink():raise ValueError("invalid executable or output")
    for i in range(1,p["frames"]+1):
        f=root/("frame-%06d.png"%i)
        if not f.is_file() or f.is_symlink() or f.stat().st_size>32*1024*1024:raise ValueError("missing or oversized frame")
    with tempfile.TemporaryDirectory(prefix="video-encode-",dir=out.parent.resolve(strict=True)) as td:
        target=Path(td)/"video.mp4"
        args=[str(exe),"-nostdin","-v","error","-threads","2","-framerate",str(p["fps"]),"-start_number","1","-i",str(root/"frame-%06d.png")]
        if audio:
            a=Path(audio).resolve(strict=True)
            if a.suffix.lower()!=".wav" or not a.is_file() or a.stat().st_size>128*1024*1024:raise ValueError("trusted WAV required")
            args+=["-i",str(a),"-map","0:v:0","-map","1:a:0","-c:a","aac","-af","apad"]
        else:args+=["-an"]
        args+=["-frames:v",str(p["frames"]),"-t",str(p["duration_seconds"]),"-vf",f"scale={p['width']}:{p['height']}","-c:v","libx264","-pix_fmt","yuv420p","-threads","2","-movflags","+faststart","-n",str(target)]
        subprocess.run(args,check=True,timeout=180,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        if not target.is_file() or target.stat().st_size<32:raise ValueError("encode failed")
        os.link(target,out)
    return {"created":True,"frames":p["frames"],"bytes":out.stat().st_size}
