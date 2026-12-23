#!/usr/bin/env python3
"""Extract original-resolution frames with source presentation timestamps."""
import argparse, json, math, pathlib, shutil, subprocess, re

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=pathlib.Path); p.add_argument('output', type=pathlib.Path)
    p.add_argument('--start', type=float, default=0); p.add_argument('--duration', type=float, default=60)
    p.add_argument('--fps', type=float, default=2); p.add_argument('--max-frames', type=int, default=600)
    a=p.parse_args()
    if not all(math.isfinite(x) for x in (a.start,a.duration,a.fps)) or a.start<0 or a.duration<=0 or not 0<a.fps<=30 or not 1<=a.max_frames<=2000 or math.ceil(a.duration*a.fps)+2>a.max_frames: p.error('Invalid interval or frame budget; shorten the batch.')
    src=a.input.resolve(strict=True)
    if not src.is_file(): p.error('Input must be a local file')
    for tool in ('ffmpeg','ffprobe'):
        if not shutil.which(tool): p.error(f'{tool} not installed')
    meta=json.loads(run(['ffprobe','-v','error','-protocol_whitelist','file','-show_format','-show_streams','-of','json',str(src)]).stdout)
    if not any(s['codec_type']=='video' for s in meta['streams']): p.error('No video stream')
    out=a.output.resolve(); out.mkdir(parents=True,exist_ok=False)
    (out/'metadata.json').write_text(json.dumps(meta,indent=2))
    # Select actual decoded frames rather than synthesizing a constant-rate timeline.
    vf=f"trim=start={a.start}:end={a.start+a.duration},select='isnan(prev_selected_t)+gte(t-prev_selected_t,{1/a.fps-0.000001:.12f})',showinfo"
    cmd=['ffmpeg','-nostdin','-n','-hide_banner','-loglevel','info','-protocol_whitelist','file','-copyts','-start_at_zero','-ss',str(a.start),'-i',str(src),'-map','0:v:0','-an','-sn','-dn','-vf',vf,'-fps_mode','vfr','-frames:v',str(a.max_frames),'-threads','1','-avoid_negative_ts','disabled',str(out/'frame_%06d.png')]
    result=run(cmd)
    times=[float(x) for x in re.findall(r'\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:\s*([-+\d.eE]+)',result.stderr)]
    frames=sorted(out.glob('frame_*.png'))
    if not frames or len(times)!=len(frames): raise RuntimeError('No frames or timestamp mismatch; inspect input and retry in a new directory')
    manifest={'source':str(src),'requested_start_seconds':a.start,'requested_duration_seconds':a.duration,'requested_fps':a.fps,'timestamp_basis':'decoded presentation timestamps normalized to input start','frames':[{'file':f.name,'seconds':round(t,6)} for f,t in zip(frames,times)]}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2))
    print(f'{len(frames)} frames; manifest: {out / "manifest.json"}')
if __name__=='__main__': main()
