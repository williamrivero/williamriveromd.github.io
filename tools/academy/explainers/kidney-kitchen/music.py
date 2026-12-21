"""Original music bed for the no-presenter Reel (Dec 21 2026): warm pads, a soft plucked arpeggio and a light shaker over
C-G-Am-F at 92 bpm, synthesized here (no licensed track). Usage: python3 music.py out.wav seconds"""
import sys, wave, numpy as np
SR = 44100; out, dur = sys.argv[1], float(sys.argv[2]) + 1.0
n = int(SR * dur); t = np.arange(n) / SR
L = np.zeros(n, np.float32); R = np.zeros(n, np.float32)
beat = 60 / 92; bar = beat * 4
def hz(m): return 440 * 2 ** ((m - 69) / 12)
CH = [[48, 55, 60, 64, 67], [43, 50, 59, 62, 67], [45, 52, 57, 60, 64], [41, 48, 57, 60, 65]]
nb = int(dur / bar) + 1
for b in range(nb):
    ch = CH[b % 4]; s0 = int(b * bar * SR); s1 = min(n, int((b + 1) * bar * SR) + int(.6 * SR))
    if s0 >= n: break
    tt = np.arange(s1 - s0) / SR; env = np.minimum(1, tt / .8) * np.exp(-np.maximum(0, tt - bar) * 4)
    for k, m in enumerate(ch[1:]):  # pad: two slightly detuned sines per note
        f = hz(m); v = (np.sin(2 * np.pi * f * tt) + np.sin(2 * np.pi * f * 1.003 * tt + k)) * .035 * env
        L[s0:s1] += v * (1 - k * .12); R[s0:s1] += v * (.64 + k * .12)
    fb = hz(ch[0] - 12); bv = np.sin(2 * np.pi * fb * tt) * .09 * env  # bass
    L[s0:s1] += bv; R[s0:s1] += bv
    arp = [ch[2] + 12, ch[3] + 12, ch[4] + 12, ch[3] + 12]
    for i in range(8):  # eighth-note pluck
        a0 = s0 + int(i * beat / 2 * SR); a1 = min(n, a0 + int(.7 * SR))
        if a0 >= n: break
        ta = np.arange(a1 - a0) / SR; f = hz(arp[i % 4]); e = np.exp(-ta * 6) * np.minimum(1, ta / .004)
        v = (np.sin(2 * np.pi * f * ta) + .3 * np.sin(4 * np.pi * f * ta)) * .05 * e
        pan = .35 + .3 * (i % 2); L[a0:a1] += v * (1 - pan); R[a0:a1] += v * pan
    rng = np.random.default_rng(b)
    for i in range(8):  # shaker on the off-beats
        a0 = s0 + int((i + .5) * beat / 2 * SR); a1 = min(n, a0 + int(.08 * SR))
        if a0 >= n: break
        ta = np.arange(a1 - a0) / SR; nz = rng.standard_normal(a1 - a0) * np.exp(-ta * 60) * .012
        nz = np.diff(nz, prepend=0)  # thin it out (high-pass)
        L[a0:a1] += nz; R[a0:a1] += nz * .8
fade = np.minimum(1, np.minimum(t / 1.5, (dur - t) / 2.5)).astype(np.float32)
st = np.stack([L * fade, R * fade], 1); st /= max(1e-6, np.abs(st).max()) / .7
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
