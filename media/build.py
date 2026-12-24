#!/usr/bin/env python3
"""Cut the README media from the project recordings.

    media/build.py <recordings-dir> [name ...]   encode and update README.md ("film" is the opening)
    media/build.py --readme                      only redraw the film and walls in README.md
    media/build.py --check                       verify links, leftovers and byte budgets

README.md marks each wall with <!-- wall a b | c --> ... <!-- /wall -->: clips in order, rows split by |.
A project with no "cut" in projects.json shows as a closed spine: its colour and name, no clip.
One marked "drawing" is a finding, drawn by findings.py instead of cut from a recording.

Recordings live at <recordings-dir>/<clip>/, as master.mp4 or wide.mp4. projects.json says which part of each to use.
Output names carry a content hash because GitHub's image proxy caches by URL.
Needs ffmpeg with SVT-AV1, cwebp, numpy and Pillow:
uv run --no-project --with numpy --with pillow python media/build.py ...
"""
import hashlib, json, pathlib, re, subprocess, sys, tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from findings import drawing

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS, README, FONT = ROOT / 'assets', ROOT / 'README.md', ROOT / 'media/familjen.woff2'
CONFIG = json.loads((ROOT / 'media/projects.json').read_text())
PROJECTS, FILM = CONFIG['projects'], CONFIG['film']
PHONE_BUDGET, DESKTOP_BUDGET = 1_000_000, 14_000_000
FPS = 60
PRESET = 5
# Safari decodes every frame since the last keyframe again for each new one. At 60 fps with one keyframe, phone clips
# played at a quarter of their real speed in iPhone Safari. At 30 fps only the largest ones lagged, so those and the film
# also get more keyframes. The smaller tiles don't, because a keyframe can show as a small jump in sharpness.
PHONE_FPS = 30
KEYFRAME_EVERY = {'full': 1.25, 'film': .85}  # seconds, on phones
PHONE_SECONDS = 2.5  # keeps the phone media within its budget
# Tiles are thirds of GitHub's 846 px column, or of a 360 px column on phones, at twice the pixels.
TILES = {'full': ((1692, 846), (720, 360)), 'wide': ((1128, 686), (480, 292)),
         'tall': ((564, 686), (240, 292)), 'square': ((564, 564), (240, 240)), 'half': ((846, 530), (360, 226))}
WIDTHS = {1692: '100%', 1128: '66.66%', 846: '50%', 564: '33.33%'}
BAR = ((88, 42, 26), (50, 25, 12))  # height, type size and left inset of a tile's name


def ffmpeg(*args, **kwargs):
    subprocess.run(['ffmpeg', '-v', 'error', '-nostdin', '-y', *map(str, args)], check=True, **kwargs)


def av1(crf):
    return ('-c:v', 'libsvtav1', '-preset', PRESET, '-crf', crf, '-svtav1-params', 'tune=0', '-pix_fmt', 'yuv420p',
            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-map_metadata', -1)


LOSSLESS = ('-c:v', 'libx264', '-preset', 'ultrafast', '-qp', 0, '-pix_fmt', 'yuv420p',
            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709')


def calmest(loop):
    """The frame of a loop with the least motion in the half second before it and the quarter second after it."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(loop), '-vf', 'scale=320:180,format=gray', '-f', 'rawvideo', '-'],
                         check=True, stdout=subprocess.PIPE).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, 180 * 320).astype(np.int16)
    motion = np.abs(frames - np.roll(frames, 1, 0)).mean(1)  # motion[i] is the step into frame i
    nearby = sum(np.roll(motion, i) for i in range(-FPS // 4, FPS // 2))
    return int(np.flatnonzero(nearby <= nearby.min() + .1)[-1])


def encode(loop, start, crf, out, phone, keyframe_every=None):
    """Encode a loop from the given frame on. The last frames are the most compressed and the first is the sharpest,
    so a loop that restarts right after a dissolve or a slide visibly snaps into focus."""
    count, rate = frame_count(loop), PHONE_FPS if phone else FPS
    keyframes = ()
    if phone:
        frames = -(-count * rate // FPS)
        keyframes = '-g', -(-frames // max(1, round(frames / rate / keyframe_every))) if keyframe_every else frames
    ffmpeg('-i', loop, '-filter_complex', f'[0:v]split[a][b];[a]trim=start_frame={start},setpts=PTS-STARTPTS[tail];'
           f'[b]trim=end_frame={max(start, 1)},setpts=PTS-STARTPTS[head];[tail][head]concat,trim=end_frame={count},fps={rate}',
           *av1(crf), *keyframes, out, stderr=subprocess.PIPE)


def frame_count(video):
    return int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets',
                               '-of', 'csv=p=0', str(video)], check=True, capture_output=True, text=True).stdout)


def recording(recordings, clip):
    return next(path for name in ('master.mp4', 'wide.mp4') if (path := recordings / clip / name).exists())


def framed(crop, size):
    """Crop [x, y, width] (fractions of the frame) to the shape of size and scale it."""
    (x, y, width), (w, h) = crop, size
    return f'crop=iw*{width}:iw*{width}*{h}/{w}:iw*{x}:ih*{y},scale={w}:{h}:flags=lanczos,setsar=1,fps={FPS}'


def name_plate(project, size, type_size, inset, phone):
    name = project.get('short', project['name']) if phone else project['name']
    plate = Image.new('RGB', size, project['ground'])
    font = ImageFont.truetype(FONT, type_size)
    font.set_variation_by_axes([600])
    draw, x = ImageDraw.Draw(plate), inset
    for i, letter in enumerate(name):  # Pillow has no letter-spacing
        draw.text((x, size[1] / 2), letter, project['ink'], font, anchor='lm')
        x += font.getlength(name[i:i + 2]) - font.getlength(name[i + 1:i + 2]) - .03 * type_size
    return plate


def tile(recordings, clip, phone, out):
    project = PROJECTS[clip]
    cut = project['cut'] | (project['cut'].get('phone', {}) if phone else {})
    size = TILES[project['tile']][phone]
    bar, type_size, inset = BAR[phone]
    length = min(cut['for'], PHONE_SECONDS) if phone else cut['for']
    blend = min(cut.get('blend', .25), length / 8)  # the end dissolves into the start, so a take loops without a jump
    with tempfile.NamedTemporaryFile(suffix='.png') as plate, tempfile.NamedTemporaryFile(suffix='.mkv') as loop:
        name_plate(project, (size[0], bar), type_size, inset, phone).save(plate.name)
        graph = (f'[0:v]{framed(cut["crop"], size)},setpts=PTS-STARTPTS,split[a][b];'
                 f'[a]trim={blend}:{length},setpts=PTS-STARTPTS[body];[b]trim=0:{blend},setpts=PTS-STARTPTS[head];'
                 f'[body][head]xfade=duration={blend}:offset={length - 2 * blend:.4f}[clip];'
                 f'[clip]pad=iw:ih+{bar}[tall];[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[plate];'
                 f'[tall][plate]overlay=0:{size[1]}')
        crf = project.get('crf', 36)
        if phone:
            crf = project.get('phone_crf', min(61, crf + 18))
        ffmpeg('-ss', cut['at'], '-t', length, '-i', recording(recordings, clip), '-i', plate.name,
               '-filter_complex', graph, *LOSSLESS, loop.name, stderr=subprocess.PIPE)
        encode(loop.name, round(cut['start'] * FPS) if 'start' in cut else calmest(loop.name), crf, out, phone, KEYFRAME_EVERY.get(project['tile']))


def film(recordings, phone, out):
    """A shelf of project spines. Each opens in turn, sideways on desktop and downwards on phones."""
    names = [shot['clip'] for shot in FILM['shots']]
    opening_order = [i for i, shot in enumerate(FILM['shots']) if 'at' in shot]  # the rest stay closed
    count = len(names)
    spine = 56 if phone else 80
    breadth, length = (720, 400 + spine * count) if phone else (846, 1692)
    room = length - spine * count
    clip_size = (breadth, room) if phone else (room, breadth)
    hold, move = round(FILM['hold'] * FPS), round(FILM['move'] * FPS)
    step = hold + move
    plates = []
    for clip in names:
        plate = name_plate(PROJECTS[clip], (breadth, spine), 27 if phone else 44, 16 if phone else 28, phone)
        # Work along the shelf's own axis: desktop frames are transposed so both layouts stack downwards.
        plates.append(np.asarray(plate) if phone else np.asarray(plate.rotate(90, expand=True)).transpose(1, 0, 2))

    def frames(shot):
        seconds = (step + move) / FPS
        command = ['ffmpeg', '-v', 'error', '-nostdin', '-ss', str(shot.get('phone_at', shot['at']) if phone else shot['at']), '-t', str(seconds), '-i', str(recording(recordings, shot['clip'])),
                   '-vf', framed(shot['phone'] if phone else shot['crop'], clip_size) + f',tpad=stop_mode=clone:stop_duration={seconds}',
                   '-frames:v', str(step + move), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
        w, h = clip_size
        with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
            while len(data := process.stdout.read(w * h * 3)) == w * h * 3:
                frame = np.frombuffer(data, np.uint8).reshape(h, w, 3)
                yield frame if phone else frame.transpose(1, 0, 2)

    width, height = (breadth, length) if phone else (length, breadth)
    loop = tempfile.NamedTemporaryFile(suffix='.mkv')
    encoder = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{width}x{height}', '-r', str(FPS), '-i', '-',
                                '-vf', 'scale=out_color_matrix=bt709:out_range=tv', *map(str, LOSSLESS), loop.name], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    first = frames(FILM['shots'][opening_order[0]])
    opening = [next(first).copy() for _ in range(move)]  # shown as the film wraps round
    current = first
    canvas = np.empty((length, breadth, 3), np.uint8)
    for turn, index in enumerate(opening_order):
        last = turn == len(opening_order) - 1
        following = opening_order[0 if last else turn + 1]
        upcoming = iter(opening) if last else frames(FILM['shots'][following])
        for t in range(step):
            progress = max(0, (t - hold + 1) / move)
            progress = 4 * progress ** 3 if progress < .5 else 1 - (2 - 2 * progress) ** 3 / 2
            grown = round(room * progress)
            shown = {index: (next(current), room - grown)}
            if t >= hold:
                shown[following] = (next(upcoming), grown)
            y = 0
            for i, plate in enumerate(plates):
                canvas[y:y + spine] = plate
                y += spine
                if i in shown and shown[i][1]:
                    frame, extent = shown[i]
                    start = (room - extent) // 2
                    canvas[y:y + extent] = frame[start:start + extent]
                    y += extent
            encoder.stdin.write((canvas if phone else canvas.transpose(1, 0, 2)).tobytes())
        current = upcoming
    encoder.stdin.close()
    if encoder.wait():
        raise RuntimeError('film encode failed')
    encode(loop.name, hold // 2, FILM['crf'][phone], out, phone, KEYFRAME_EVERY['film'])


def publish(name, suffix, data):
    file = f'{name}.{hashlib.sha256(data).hexdigest()[:8]}{suffix}'
    for old in published(name):
        if old.endswith(suffix) and old.count('.') == suffix.count('.') + 1:
            (ASSETS / old).unlink()
    (ASSETS / file).write_bytes(data)
    print(f'{len(data) / 1000:7.0f} kB  {file}', flush=True)


def published(name):
    return sorted(p.name for p in ASSETS.iterdir() if re.fullmatch(rf'{re.escape(name)}\.[0-9a-f]{{8}}(\.phone)?\.(avif|webp)', p.name))


def picture(name, alt, width):
    files = {re.sub(r'^.*?\.[0-9a-f]{8}', '', file): f'./assets/{file}' for file in published(name)}
    motion = '(prefers-reduced-motion: no-preference)'
    sources = [('.phone.avif', f'(max-width: 640px) and {motion}'), ('.avif', motion), ('.phone.webp', '(max-width: 640px)')]
    kinds = {'.avif': ' type="image/avif"', '.webp': ''}
    return ('<picture>' + ''.join(f'<source media="{media}"{kinds[suffix[-5:]]} srcset="{files[suffix]}">' for suffix, media in sources if suffix in files)
            + f'<img align="top" width="{width}" src="{files[".webp"]}" alt="{alt}"></picture>')


def wall(match):
    def tile_link(clip):
        project = PROJECTS[clip]
        return f'<a href="{project["link"]}">{picture(clip, project.get("alt", project["name"]), WIDTHS[TILES[project["tile"]][0][0]])}</a>'
    rows = [''.join(map(tile_link, row.split())) for row in match[1].split('|')]
    return f'<!-- wall {match[1].strip()} -->\n\n{"<br>".join(rows)}\n\n<!-- /wall -->'


def write_readme():
    text = re.sub(r'<!-- wall (.*?) -->.*?<!-- /wall -->', wall, README.read_text(), flags=re.S)
    opening = f'<a href="{FILM["link"]}">{picture("film", FILM["alt"], "100%")}</a>'
    README.write_text(re.sub(r'<!-- film -->.*?<!-- /film -->', f'<!-- film -->\n\n{opening}\n\n<!-- /film -->', text, flags=re.S))


def commonest_colours(image, count):
    """Snap the many shades along smoothed edges to the commonest ones. Flat colours stay exact and the file shrinks by half."""
    pixels = np.asarray(image).reshape(-1, 3).astype(int)
    shades, which, uses = np.unique(pixels, axis=0, return_inverse=True, return_counts=True)
    kept = shades[np.argsort(-uses)[:count]]
    snapped = kept[((shades[:, None] - kept) ** 2).sum(2).argmin(1)]
    return Image.fromarray(snapped[which.reshape(-1)].reshape(image.height, image.width, 3).astype(np.uint8))


def still_tile(clip):
    """A closed spine, or a finding's drawing above its name."""
    project = PROJECTS[clip]
    for size, bar, phone, suffix in zip(TILES[project['tile']], BAR, (0, 1), ('.webp', '.phone.webp')):
        with tempfile.NamedTemporaryFile(suffix='.webp') as out:
            image = name_plate(project, (size[0], bar[0]), *bar[1:], phone)
            if project.get('drawing'):
                plate, image = image, Image.new('RGB', (size[0], size[1] + bar[0]))
                image.paste(drawing(clip, project, size, FONT, phone))
                image.paste(plate, (0, size[1]))
                image = commonest_colours(image, 28)
            image.save(out.name, lossless=True, quality=100, method=6)
            publish(clip, suffix, pathlib.Path(out.name).read_bytes())


def build(recordings, names):
    ASSETS.mkdir(exist_ok=True)
    for name in names or ['film', *PROJECTS]:
        if name != 'film' and 'cut' not in PROJECTS[name]:
            for old in published(name):
                (ASSETS / old).unlink()
            still_tile(name)
            continue
        with tempfile.TemporaryDirectory() as tmp:
            for phone, suffix in ((0, '.avif'), (1, '.phone.avif')):
                out = pathlib.Path(tmp) / f'clip{suffix}'
                film(recordings, phone, out) if name == 'film' else tile(recordings, name, phone, out)
                publish(name, suffix, out.read_bytes())
                still = pathlib.Path(tmp) / 'still.webp'
                frame = pathlib.Path(tmp) / 'still.png'
                ffmpeg('-i', out, '-map', '0:v:0', '-frames:v', 1, frame)
                subprocess.run(['cwebp', '-quiet', '-q', '84', str(frame), '-o', str(still)], check=True)
                publish(name, suffix.replace('avif', 'webp'), still.read_bytes())
    write_readme()


def check():
    linked = set(re.findall(r'\./assets/([^"\s]+)', README.read_text()))
    present = {p.name for p in ASSETS.iterdir()}
    # What a visitor downloads: the clips, and the stills of tiles that have no clip.
    moving = {f.split('.')[0] for f in present if f.endswith('.avif')}
    loaded = [f for f in linked & present if f.endswith('.avif') or f.split('.')[0] not in moving]
    phone, desktop = (sum((ASSETS / f).stat().st_size for f in loaded if ('.phone.' in f) == want) for want in (True, False))
    print(f'phone {phone / 1000:.0f} kB, desktop {desktop / 1000:.0f} kB')
    problems = [f'missing: {f}' for f in linked - present] + [f'unused: {f}' for f in present - linked]
    problems += [f'carries an AI credit: {f}' for f in present if re.search(rb'c2pa|anthropic|claude', (ASSETS / f).read_bytes(), re.I)]
    problems += ['phone media over budget'] * (phone > PHONE_BUDGET) + ['desktop media over budget'] * (desktop > DESKTOP_BUDGET)
    sys.exit('\n'.join(problems) or None)


if __name__ == '__main__':
    if sys.argv[1:] == ['--check']:
        check()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1:] == ['--readme']:
        sys.exit(write_readme())
    build(pathlib.Path(sys.argv[1]), sys.argv[2:])
