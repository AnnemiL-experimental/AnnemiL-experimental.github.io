"""December 2026: following the elephants. They are modelled in herd.metal and drawn by herd.swift; herd.js walks them along the page.
Delete a picture in assets/issues/herd/ to have it drawn again."""
import json, pathlib, subprocess, tempfile

# name: width, height, scene, calf?, centre x, centre y, metres high (or how close, for the two big pictures), frames of the walk, frames to a row
PICS = {
    'walk': (576, 432, 0, 0, .55, 1.72, 3.9, 20, 5), 'calf': (320, 240, 0, 1, .55, 1.72, 3.9, 20, 5), 'me': (128, 160, 1, 0, 0, .86, 1.9, 20, 10),
    'shelf': (560, 560, 4, 0, 0, 1.02, 2.3, 1, 1), 'pot': (176, 176, 5, 0, .02, .25, .62, 1, 1), 'wire': (384, 240, 6, 0, 0, .1, .74, 1, 1),
    'yard': (2400, 1600, 2, 0, 0, .04, 1, 0, 1), 'yard-tall': (1080, 2000, 2, 0, 0, .10, .56, 0, 1),
    'bed': (2400, 1400, 3, 0, 0, 0, 1, 0, 1), 'bed-tall': (1200, 1500, 3, 0, -.02, .10, .56, 0, 1), 'cover': (900, 1200, 2, 0, .0, .20, .74, 0, 1),
}
def bake(root):
    (root / 'herd').mkdir(exist_ok=True); here = pathlib.Path(__file__).parent
    todo = [dict(zip(('w', 'h', 'scene', 'kid', 'cx', 'cy', 'span', 'frames', 'cols'), x), out=str(root / f'herd/{k}.jpg'), phase=0) for k, x in PICS.items() if not (root / f'herd/{k}.jpg').exists()]
    if not todo: return
    t = pathlib.Path(tempfile.mkdtemp()); (t / 'jobs.json').write_text(json.dumps(todo))
    subprocess.run(['swiftc', '-O', str(here / 'herd.swift'), '-o', str(t / 'herd')], check=True, capture_output=True)
    subprocess.run([str(t / 'herd'), str(here / 'herd.metal'), str(t / 'jobs.json')], check=True)

def place(posts):
    """Which side of the track a post is on. Long ones take more room; a run of short ones stays on one side."""
    out, side, run = [], 'l', 0
    for n, shots in posts:
        big = n > 260 or shots
        if run >= (1 if big else 3): side, run = 'r' if side == 'l' else 'l', 0
        run += 3 if big else 1; out.append(side)
    return out
