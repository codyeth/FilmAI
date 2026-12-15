"""Soát prompt video Flow (Omni/Veo) trước khi tốn credit.

  python lint_prompt.py prompts.json            # JSON: list hoặc dict có trường "prompt"
  python lint_prompt.py s01.txt s02.txt         # mỗi file .txt/.md là một prompt
  python lint_prompt.py --text "Vertical 9:16 ..."
  python lint_prompt.py prompts.json --keyframe # prompt ảnh Nano Banana: cho phép dòng Avoid:
  python lint_prompt.py prompts.json --no-camera-words   # dự án có hậu kỳ giả rung điện thoại

Mã thoát: 0 khi không có LOI, 1 khi có LOI. CANH BAO không làm hỏng mã thoát.
"""
import json
import re
import sys

MAX_CHARS = 8000  # 01/10: dán cả prompt vào Flow không bị chặn ở 4000

# Nhóm từ gọi ra lỗi đã thấy trên Flow (xem references/failures.md). So nguyên từ + đuôi thường gặp.
BANNED = {
    'thiết bị/màn hình': 'phone smartphone camera cameraman selfie filming film photo photograph screen tv television tablet laptop tripod drone monitor',
    'mạng xã hội': 'vlog vlogger tiktok instagram reels reel livestream influencer pov youtube',
    'bề mặt có chữ': 'sign signage neon banner poster menu billboard flag lantern jersey bib logo text caption subtitle subtitles title label lettering typography watermark',
    'merch/thương hiệu': 'brand bag tote backpack cap hat hoodie bottle can sneakers sportswear uniform balloon tent',
    'chạm người': 'hug kiss carry piggyback lift partner spin embrace cuddle',
    'đạo cụ trong tay': 'hand hands tray plate ball frisbee toss catch drink eat bite knife fork cup glass beer juice confetti',
    'nước/lửa': 'pool swim swimming splash fountain fire candle torch smoke firework sparkler',
    'trẻ em/động vật': 'kid kids child children baby toddler dog cat bird puppy',
    'hát/hô': 'sing singing song chant shout anthem karaoke microphone mic rap',
    'động tác lớn': 'run running jump jumping flip fall falling climb pose posing stretch chase',
    'sau lưng': 'follow following behind backs',
    'nhịp kể chuyện/cắt cảnh': 'then next finally suddenly reveal reveals enter enters begin begins start starts cut transition',
    'cận cảnh': 'closeup macro finger fingers wrist fist',
    'đứng im/xếp hàng': 'rows audience frozen freeze statue unison',
    'nhân bản': 'identical twin twins clone',
    'ánh sáng rủi ro': 'backlit silhouette strobe flare reflection mirror window glare laser',
    'da nhựa': 'flawless perfect 8k',
}
PHRASES = {
    'chạm người': ['hold hands', 'holding hands', 'high five', 'face to face', 'arm in arm'],
    'sau lưng': ['walk away', 'walks away', 'the back of', 'from behind'],
    'cận cảnh': ['close up', 'close-up', 'extreme close'],
    'đứng im/xếp hàng': ['line up', 'lined up', 'stand still', 'standing still', 'all together', 'look at the camera', 'looking at the camera'],
    'nhịp kể chuyện/cắt cảnh': ['cut to', 'hard cut', 'jump cut', 'another location', 'at the end', 'at first'],
    'thay đồ': ['put on', 'puts on', 'take off', 'takes off', 'shrugs off'],
    'da nhựa': ['ultra hd', 'perfect skin'],
}
CAMERA_WORDS = 'pan panning shake shaky zoom zooming tilt tilting focus handheld foreground dolly orbit crane'
CAMERA_FAMILIES = {
    'pan': r'\bpan(s|ning)?\b', 'tilt': r'\btilt(s|ing)?\b', 'zoom': r'\bzoom(s|ing)?\b',
    'push/pull': r'\b(push(es|ing)?[- ]in|pull(s|ing)?[- ](back|out)|dolly)\b', 'orbit/arc': r'\b(orbit(s|ing)?|arc(s|ing)?)\b',
    'truck/glide': r'\b(truck(s|ing)?|glide(s|ing)?|drift(s|ing)?|slide(s)? sideways)\b', 'crane': r'\b(crane|pedestal|rise(s)? up)\b',
    'follow/track': r'\b(track(s|ing)?|follow(s|ing)?)\b', 'handheld': r'\bhandheld\b', 'whip': r'\bwhip\b',
}
NEGATION = re.compile(r'\b(no|not|never|without|avoid|don\'?t|doesn\'?t|nobody|nothing|none)\b', re.I)
TIMESTAMP = re.compile(r'\b\d+(\.\d+)?\s*(s|sec|seconds?)?\s*[-–—]\s*\d+(\.\d+)?\s*(s|sec|seconds?)\b|\bsecond\s+\d+\b|\b\d+:\d\d\b', re.I)
PLACEHOLDER = re.compile(r'<[^>]+>|\bundefined\b|\bnull\b|\bTODO\b|same as above|as above', re.I)
QUOTE = re.compile(r'"([^"]+)"|“([^”]+)”')


def forms(w):
    out = {w, w + 's', w + 'es', w + 'ed', w + 'ing', w + 'er', w + 'ers'}
    if w.endswith('e'):
        out |= {w[:-1] + 'ing', w + 'd'}
    if w.endswith('y'):
        out.add(w[:-1] + 'ies')
    if len(w) > 2 and w[-1] not in 'aeiouwy' and w[-2] in 'aeiou':
        out |= {w + w[-1] + 'ing', w + w[-1] + 'ed'}
    return out


def build_index(no_camera):
    idx = {}
    groups = dict(BANNED)
    if no_camera:
        groups['từ camera (hậu kỳ lo)'] = CAMERA_WORDS
    for g, ws in groups.items():
        for w in ws.split():
            for f in forms(w):
                idx.setdefault(f, (g, w))
    return idx


def lint(prompt, keyframe=False, no_camera=False, idx=None):
    errs, warns = [], []
    idx = idx or build_index(no_camera)
    n = len(prompt)
    if n > MAX_CHARS:
        errs.append('dài %d ký tự > %d (quá dài bất thường)' % (n, MAX_CHARS))
    if not prompt.strip():
        errs.append('prompt rỗng')

    body = prompt
    if keyframe:  # dòng Avoid: của ảnh được phép chứa từ cấm
        body = '\n'.join(l for l in prompt.splitlines() if not l.strip().lower().startswith('avoid'))
    # lời thoại trong ngoặc kép không soát từ cấm (ngôn ngữ khác, tự nhiên)
    spoken = [a or b for a, b in QUOTE.findall(body)]
    scan = QUOTE.sub(' ', body).lower()

    hits = {}
    for w in re.findall(r"[a-z0-9']+", scan):
        if w in idx:
            g, base = idx[w]
            hits.setdefault(g, set()).add(w)
    for g, ps in PHRASES.items():
        for p in ps:
            if re.search(r'\b' + re.escape(p) + r'\b', scan):
                hits.setdefault(g, set()).add(p)
    for g, ws in sorted(hits.items()):
        errs.append('từ gọi lỗi [%s]: %s' % (g, ', '.join(sorted(ws))))

    if not keyframe:
        plain = QUOTE.sub(' ', prompt)
        for m in NEGATION.finditer(plain):
            tail = ' '.join(plain[m.start():].split()[:5]).rstrip('.,;:')
            warns.append('phủ định "%s": nếu sau đó là đồ vật/danh từ thì nó sẽ bị vẽ ra, viết khẳng định thay' % tail)
    if TIMESTAMP.search(re.sub(r'\b(9:16|16:9|1:1|4:5|5:4|4:3|3:4|21:9|2:3|3:2)\b', ' ', prompt)):
        warns.append('có mốc giờ kiểu "0-4s": Omni dễ tự cắt cảnh; chỉ giữ nếu chắc chắn cần')
    ph = sorted(set(m.group(0) for m in PLACEHOLDER.finditer(prompt)))
    if ph:
        errs.append('còn chỗ trống hoặc tham chiếu ngoài: %s' % ', '.join(ph))

    fams = [f for f, rx in CAMERA_FAMILIES.items() if re.search(rx, scan)]
    if len(fams) > 2:
        errs.append('quá nhiều kiểu camera (%s): mỗi clip một chuyển động chính' % ', '.join(fams))
    elif len(fams) == 2:
        warns.append('2 kiểu camera (%s): chắc chắn đó là một chuyển động liền?' % ', '.join(fams))
    if re.search(r'\blocked[- ]off\b|\bstatic camera\b', scan) and fams:
        errs.append('vừa "locked-off" vừa có chuyển động máy')
    if re.search(r'\b(volumetric|god rays|light beams?)\b', scan) and not re.search(r'\b(mist|fog|haze|dust|steam|rain)\b', scan):
        warns.append('ánh sáng thể tích mà không có sương/bụi/hơi nước làm môi trường')

    for s in spoken:
        words = len(s.split())
        if words > 25:
            warns.append('thoại dài %d từ: khoảng 2-2.5 từ/giây, có vừa thời lượng?' % words)
    if re.search(r'\b(reference image|image 1|first reference)\b', scan) is None and re.search(r'\breference\b', scan):
        warns.append('nhắc "reference" nhưng không nói rõ thứ tự ảnh')
    return errs, warns


def load(args):
    items = []
    for a in args:
        if a.lower().endswith('.json'):
            with open(a, encoding='utf-8-sig') as f:
                data = json.load(f)
            if isinstance(data, dict):
                data = data.get('items') or data.get('prompts') or [data]
            for i, it in enumerate(data):
                if isinstance(it, str):
                    items.append(('%s#%d' % (a, i + 1), it))
                else:
                    items.append(('%s#%s' % (a, it.get('id') or it.get('title') or i + 1), it.get('prompt', '')))
        else:
            with open(a, encoding='utf-8-sig') as f:
                items.append((a, f.read()))
    return items


def main(argv):
    keyframe = '--keyframe' in argv
    no_camera = '--no-camera-words' in argv
    argv = [a for a in argv if a not in ('--keyframe', '--no-camera-words')]
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if argv[0] == '--text':
        items = [('text', ' '.join(argv[1:]))]
    else:
        items = load(argv)
    idx = build_index(no_camera)
    bad = 0
    for name, p in items:
        errs, warns = lint(p, keyframe, no_camera, idx)
        status = 'LOI' if errs else ('CANH BAO' if warns else 'ok')
        print('%s: %s (%d ký tự)' % (name, status, len(p)))
        for e in errs:
            print('   LOI       ' + e)
        for w in warns:
            print('   CANH BAO  ' + w)
        bad += bool(errs)
    print('---- %d prompt, %d có LOI' % (len(items), bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main(sys.argv[1:]))

