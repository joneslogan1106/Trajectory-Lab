#!/usr/bin/env python3
"""Fetches the preselected NASA/public-domain media into the repository's media tree."""
from pathlib import Path
from urllib.request import Request, urlopen
import sys, time
ROOT=Path(__file__).resolve().parent
VIDEO=ROOT/'media'/'video'; STILLS=ROOT/'media'/'stills'
ASSETS=[
 (VIDEO/'challenger-sts51l-liftoff.ogv','https://commons.wikimedia.org/wiki/Special:Redirect/file/Challenger_(STS-51-L)_Liftoff.ogv'),
 (VIDEO/'challenger-sts51l-launch-breakup.ogv','https://commons.wikimedia.org/wiki/Special:Redirect/file/Challenger_Launch_and_Breakup.ogv'),
 (VIDEO/'columbia-sts107-launch.ogv','https://commons.wikimedia.org/wiki/Special:Redirect/file/STS-107,_Space_Shuttle_Columbia_launch.ogv'),
 (VIDEO/'shuttle-atlantis-hubble.mp4','https://svs.gsfc.nasa.gov/vis/a010000/a010200/a010211/GSFC_20080519_HST_m10211_Predator_Atlantis.mp4'),
 (VIDEO/'shuttle-cargo-bay.mp4','https://svs.gsfc.nasa.gov/vis/a010000/a010200/a010210/GSFC_20080519_HST_m10210_Atlantis_Cargo_Bay.mp4'),
 (STILLS/'challenger-sts51l.jpg','https://commons.wikimedia.org/wiki/Special:Redirect/file/STS-51-L.jpg'),
 (STILLS/'columbia-sts107.jpg','https://commons.wikimedia.org/wiki/Special:Redirect/file/Columbia_STS-107_launch.jpg'),
]
def fetch(path,url):
    if path.exists() and path.stat().st_size>1024:
        print(f'KEEP {path.relative_to(ROOT)} ({path.stat().st_size:,} bytes)'); return
    print(f'DOWNLOAD {path.name}')
    req=Request(url,headers={'User-Agent':'TrajectoryLab/2.0 (educational project; media attribution in MEDIA_CREDITS.md)'})
    last=None
    for attempt in range(4):
        try:
            with urlopen(req,timeout=90) as response, path.open('wb') as out:
                while True:
                    chunk=response.read(1024*1024)
                    if not chunk: break
                    out.write(chunk)
            if path.stat().st_size<1024: raise RuntimeError('download was unexpectedly small')
            print(f'OK {path.name}: {path.stat().st_size:,} bytes'); return
        except Exception as exc:
            last=exc
            try: path.unlink()
            except FileNotFoundError: pass
            time.sleep(2*(attempt+1))
    raise RuntimeError(f'Could not download {url}: {last}')

def main():
    VIDEO.mkdir(parents=True,exist_ok=True); STILLS.mkdir(parents=True,exist_ok=True)
    failures=[]
    for path,url in ASSETS:
        try: fetch(path,url)
        except Exception as e: failures.append(str(e)); print('ERROR',e,file=sys.stderr)
    if failures: raise SystemExit('\n'.join(failures))
    print('All required media assets are present.')
if __name__=='__main__': main()
