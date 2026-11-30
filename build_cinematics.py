#!/usr/bin/env python3
"""Assembles the ready-to-play briefing films from downloaded local footage.
VoiceLab exports are optional: put WAV files in voice/challenger.wav and voice/columbia.wav.
Without a WAV, the finished picture edit is still rendered with a clean silent audio track.
"""
from pathlib import Path
import subprocess, tempfile, shutil
ROOT=Path(__file__).resolve().parent
V=ROOT/'media'/'video'; S=ROOT/'media'/'stills'; VOICE=ROOT/'voice'
OUT=V
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

def run(args):
    subprocess.run(args,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
def exists(p):
    if not p.exists() or p.stat().st_size<1024: raise FileNotFoundError(f'Missing required media: {p}')
def title_segment(path,kicker,title,sub,duration=5):
    vf=(f"drawtext=fontfile={FONT}:text='{kicker}':fontcolor=0x91d5d2:fontsize=25:x=120:y=330:box=0," 
        f"drawtext=fontfile={FONT}:text='{title}':fontcolor=white:fontsize=72:x=120:y=390:box=0," 
        f"drawtext=fontfile={FONT}:text='{sub}':fontcolor=0xb4c1c7:fontsize=25:x=124:y=485:box=0")
    run(['ffmpeg','-y','-f','lavfi','-i',f'color=c=0x070d13:s=1920x1080:r=24:d={duration}','-vf',vf,'-an','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',str(path)])
def video_segment(src,path,duration,label,start=0):
    vf=("scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black," 
        "fps=24,drawbox=x=0:y=0:w=iw:h=54:color=black@0.45:t=fill," 
        f"drawtext=fontfile={FONT}:text='{label}':fontcolor=white@0.85:fontsize=20:x=54:y=17")
    run(['ffmpeg','-y','-ss',str(start),'-i',str(src),'-t',str(duration),'-vf',vf,'-an','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p',str(path)])
def still_segment(src,path,label,duration=6):
    vf=("scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,zoompan=z='min(zoom+0.0005,1.04)':d=144:s=1920x1080:fps=24," 
        "drawbox=x=0:y=0:w=iw:h=54:color=black@0.45:t=fill," 
        f"drawtext=fontfile={FONT}:text='{label}':fontcolor=white@0.85:fontsize=20:x=54:y=17")
    run(['ffmpeg','-y','-loop','1','-i',str(src),'-t',str(duration),'-vf',vf,'-an','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p',str(path)])
def make_score(path):
    # Original, generated low-intensity ambient bed; no third-party music is bundled.
    fc='[0:a]volume=0.045[a0];[1:a]volume=0.022[a1];[2:a]lowpass=f=260,volume=0.035[a2];[a0][a1][a2]amix=inputs=3:normalize=0,afade=t=in:st=0:d=4,afade=t=out:st=88:d=9,alimiter=limit=0.8[a]'
    run(['ffmpeg','-y','-f','lavfi','-i','sine=frequency=48:sample_rate=48000:duration=110','-f','lavfi','-i','sine=frequency=73:sample_rate=48000:duration=110','-f','lavfi','-i','anoisesrc=color=pink:amplitude=0.012:sample_rate=48000:duration=110','-filter_complex',fc,'-map','[a]','-c:a','pcm_s16le',str(path)])
def assemble(name,segments,voicefile):
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); files=[]
        for i,fn in enumerate(segments):
            p=td/f'{i:02}.mp4';fn(p);files.append(p)
        listing=td/'concat.txt';listing.write_text(''.join(f"file '{p.as_posix()}'\n" for p in files))
        silent=td/'silent.mp4'; score=td/'score.wav'
        run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(listing),'-c','copy',str(silent)])
        make_score(score)
        if voicefile.exists():
            fc='[1:a]volume=1.0[voice];[2:a]volume=0.15[bed];[voice][bed]amix=inputs=2:duration=longest:dropout_transition=1[aout]'
            run(['ffmpeg','-y','-i',str(silent),'-i',str(voicefile),'-i',str(score),'-filter_complex',fc,'-map','0:v:0','-map','[aout]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',str(OUT/name)])
        else:
            run(['ffmpeg','-y','-i',str(silent),'-i',str(score),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',str(OUT/name)])

def main():
    for p in [V/'challenger-sts51l-liftoff.ogv',V/'challenger-sts51l-launch-breakup.ogv',V/'columbia-sts107-launch.ogv',V/'shuttle-atlantis-hubble.mp4',V/'shuttle-cargo-bay.mp4',S/'challenger-sts51l.jpg',S/'columbia-sts107.jpg']: exists(p)
    ch=[lambda p:title_segment(p,'HISTORICAL MISSION FILE / 01','CHALLENGER','STS-51-L  ·  28 JANUARY 1986'),
        lambda p:still_segment(S/'challenger-sts51l.jpg',p,'KENNEDY SPACE CENTER / STS-51-L',10),
        lambda p:video_segment(V/'challenger-sts51l-liftoff.ogv',p,14,'ARCHIVAL NASA FOOTAGE / ACTUAL STS-51-L LIFTOFF',0),
        lambda p:video_segment(V/'challenger-sts51l-launch-breakup.ogv',p,4,'HISTORICAL RECORD / INVESTIGATION CONTEXT',82),
        lambda p:video_segment(V/'shuttle-atlantis-hubble.mp4',p,20,'REPRESENTATIVE SHUTTLE OPERATIONS / STS-125',4),
        lambda p:video_segment(V/'shuttle-cargo-bay.mp4',p,20,'REPRESENTATIVE PAYLOAD BAY OPERATIONS',0),
        lambda p:still_segment(S/'challenger-sts51l.jpg',p,'CHALLENGER / HISTORICAL MISSION RECORD',10),
        lambda p:title_segment(p,'ROGERS COMMISSION FINDINGS','THE DECISION BEFORE LAUNCH','REVIEW THE EVIDENCE. THEN DIRECT THE MISSION.',8)]
    co=[lambda p:title_segment(p,'HISTORICAL MISSION FILE / 02','COLUMBIA','STS-107  ·  16 JANUARY 2003'),
        lambda p:still_segment(S/'columbia-sts107.jpg',p,'KENNEDY SPACE CENTER / STS-107',10),
        lambda p:video_segment(V/'columbia-sts107-launch.ogv',p,18,'ARCHIVAL NASA FOOTAGE / ACTUAL STS-107 LAUNCH',0),
        lambda p:video_segment(V/'shuttle-atlantis-hubble.mp4',p,18,'REPRESENTATIVE SHUTTLE OPERATIONS / STS-125',5),
        lambda p:video_segment(V/'shuttle-cargo-bay.mp4',p,18,'REPRESENTATIVE PAYLOAD BAY OPERATIONS',2),
        lambda p:still_segment(S/'columbia-sts107.jpg',p,'COLUMBIA / HISTORICAL MISSION RECORD',10),
        lambda p:video_segment(V/'shuttle-atlantis-hubble.mp4',p,10,'REPRESENTATIVE SHUTTLE OPERATIONS / STS-125',18),
        lambda p:title_segment(p,'COLUMBIA ACCIDENT INVESTIGATION BOARD','THE DAMAGE WE DID NOT RESOLVE','INSPECT. ANALYZE. COMMUNICATE. ACT.',8)]
    assemble('challenger-briefing.mp4',ch,VOICE/'challenger.wav')
    assemble('columbia-briefing.mp4',co,VOICE/'columbia.wav')
    print('Rendered challenger-briefing.mp4 and columbia-briefing.mp4')
if __name__=='__main__': main()
