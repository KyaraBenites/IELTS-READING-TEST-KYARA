from pathlib import Path
import json, shutil, subprocess, concurrent.futures, os, sys
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'_site'
FILES=['index.html','style.css','app.js','bank.js','translations.js','memory.js','deep.js','reading-coach.js','audio-test.mp3','audio-index.js','audio-player.js']
voice=shutil.which('espeak-ng') or shutil.which('espeak')
assert voice and shutil.which('ffmpeg'), 'Install espeak-ng and ffmpeg'
OUT.mkdir(exist_ok=True)
for f in FILES: shutil.copy2(ROOT/f,OUT/f)
(OUT/'.nojekyll').touch()
(OUT/'audio').mkdir(exist_ok=True)
index=json.loads((ROOT/'audio-index.js').read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
assert len(index)==1113

def make(item):
    text, rel=item
    dest=OUT/rel
    wav=subprocess.run([voice,'-v','en-gb','-s','155','--stdin','--stdout'],input=text.encode('utf-8'),stdout=subprocess.PIPE,check=True).stdout
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','wav','-i','pipe:0','-ac','1','-ar','22050','-codec:a','libmp3lame','-b:a','32k',str(dest)],input=wav,check=True)
    assert dest.stat().st_size>100
    return dest.stat().st_size
items=list(index.items())
if '--test' in sys.argv: items=[items[0],items[-1]]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    total=0
    for i,size in enumerate(pool.map(make,items),1):
        total+=size
        if i%50==0: print(f'{i}/{len(items)}',flush=True)
assert total<850*1024*1024
print(f'Generated {len(items)} MP3 files, {total} bytes',flush=True)
