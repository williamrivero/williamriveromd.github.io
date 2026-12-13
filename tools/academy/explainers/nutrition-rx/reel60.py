"""~60 s Reel cut from the full Reel: scenes 0 (intro), 5 (cuisines), 10 (meal plan), 12 (sign + PDF), 13 (where to find it).
Usage: python3 reel60.py  (after make.sh reel)."""
import json, subprocess, os
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')); V = f'{REPO}/videos/tools'
TL = json.load(open('/tmp/nutrition-rx/timeline.json')); fr = [s['frames'] for s in TL['scenes']]; st = [sum(fr[:i]) for i in range(len(fr))]
KEEP = [0, 5, 10, 12, 13]; L = open('/tmp/nutrition-rx/cut.txt', 'w')
for k, i in enumerate(KEEP):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{st[i] / 30:.3f}', '-i', f'{V}/nutrition-rx-reel.mp4', '-t', f'{fr[i] / 30:.3f}',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', f'/tmp/nutrition-rx/cut{k}.mp4'], check=True)
    L.write(f"file '/tmp/nutrition-rx/cut{k}.mp4'\n")
L.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', '/tmp/nutrition-rx/cut.txt', '-c', 'copy', '-movflags', '+faststart', f'{V}/nutrition-rx-reel-60s.mp4'], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '2.5', '-i', f'{V}/nutrition-rx-reel-60s.mp4', '-frames:v', '1', '-q:v', '3', f'{V}/nutrition-rx-reel-60s.jpg'], check=True)
