"""Remonta o áudio dos vídeos v3: gera a faixa Mixkit (22,5 s, entrada 0,6 s, saída 2,5 s) separada e cola no vídeo, sem cortar."""
import sys, subprocess
from pathlib import Path
import rk_v3 as V
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
for a in V.ADS:
    if len(sys.argv) > 1 and a['id'] not in sys.argv[1:]: continue
    v = V.OUT / f"{a['id']}-v3_reels-stories-9x16.mp4"
    if not v.exists(): continue
    w = V.TMP / f"{a['id']}-v3.wav"; T = V.T
    ff('-i', V.MK / f"{a['mus']}.mp3", '-filter_complex', f'[0:a]atrim=0:{T},asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:st=0:d=0.6,afade=t=out:st={T - 2.5}:d=2.5[a]', '-map', '[a]', w)
    tmp = v.with_suffix('.tmp.mp4')
    ff('-i', v, '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp)
    tmp.replace(v)
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.split()
    print(a['id'], d, flush=True)
