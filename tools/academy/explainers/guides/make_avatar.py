"""Dr. Rivero's cartoon avatar for the Guides explainer (Nov 29 2026): cut out (rembg isnet-general-use, at 2x), the navy
suit jacket recolored to a white lab coat (shading kept; shirt, tie and cuff protected), and the moving-jaw patch.
    pip install rembg onnxruntime ; python3 make_avatar.py   ->  avatar.png, jaw.png
"""
import numpy as np, cv2
from PIL import Image
from rembg import remove, new_session
im = Image.open('avatar-original.jpg').convert('RGB')
cut = np.array(remove(im.resize((im.width * 2, im.height * 2), Image.LANCZOS), session=new_session('isnet-general-use'), post_process_mask=True)).astype(float) / 255
rgb, a = cut[..., :3], cut[..., 3]
hsv = cv2.cvtColor((rgb * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(float)
h, s, v = hsv[..., 0] * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
H, W = v.shape; yy, xx = np.mgrid[0:H, 0:W]
jacket = ((h > 185) & (h < 255) & (v < 0.62) & (s > 0.08) & (yy > 330) & (a > 0.3)).astype(np.uint8)
shirt = np.zeros((H, W), np.uint8); cv2.fillPoly(shirt, [np.array([(262, 358), (400, 358), (386, 425), (372, 552), (288, 552), (276, 425)])], 1)
cuff = np.zeros((H, W), np.uint8); cv2.fillPoly(cuff, [np.array([(84, 334), (132, 336), (136, 372), (92, 368)])], 1)
jacket[shirt > 0] = 0; jacket[cuff > 0] = 0
jacket = cv2.morphologyEx(jacket, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)), iterations=2)
n, lab, st, _ = cv2.connectedComponentsWithStats(jacket); keep = np.zeros_like(jacket)
for i in range(1, n):
    if st[i, 4] > 800: keep[lab == i] = 1
keep[shirt > 0] = 0; keep[cuff > 0] = 0; keep &= (a > 0.3)
m = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 1.0)
L = 0.78 + 0.22 * np.clip((v - 0.12) / 0.43, 0, 1) ** 0.8
out = rgb * (1 - m[..., None]) + np.stack([L * 0.97, L * 0.985, L], -1) * m[..., None]
av = Image.fromarray((np.dstack([out, a]) * 255).astype(np.uint8)); av = av.crop((0, 0, av.width, av.height - 6)); av.save('avatar.png')
arr = np.array(av).astype(np.float32); x0, y0, x1, y1 = 230, 306, 370, 384
p = arr[y0:y1, x0:x1].copy(); ph, pw = p.shape[:2]; py, px = np.mgrid[0:ph, 0:pw]
d = ((px - 70) / 60) ** 2 + ((py - 32) / 32) ** 2; mm = np.clip((1 - d) / .35, 0, 1); mm[py < 7] = 0
p[..., 3] *= cv2.GaussianBlur(mm, (0, 0), 1.2); Image.fromarray(p.astype(np.uint8)).save('jaw.png')
