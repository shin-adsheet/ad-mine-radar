# 週1のX投稿用「地雷 更新リスト」の画像と投稿文を作る
# 使い方: python3 tools/weekly_card.py weekly/2026-12-07.json
# 項目: platform / kind(新規|更新) / where(どこ) / title(何が起きる) / effect(影響) / default(初期状態) / short(投稿文用)
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
BG = (247, 246, 243); CARD = (255, 255, 255); LINE = (226, 224, 219)
FG = (28, 28, 30); SUB = (92, 92, 96); MUTED = (140, 139, 134)
ACC = (234, 106, 0); ACC_BG = (255, 241, 228)
PF = {'google': 'Google', 'meta': 'Meta', 'tiktok': 'TikTok'}
STORE = 'https://chromewebstore.google.com/detail/ibnfkbigncaookcdopdclkoficggcikd'
HERE = os.path.dirname(os.path.abspath(__file__))

def font(w, s):
    for base in ['/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc', '/usr/share/fonts/noto-cjk/NotoSansCJK-%s.ttc']:
        p = base % w
        if os.path.exists(p): return ImageFont.truetype(p, s, index=0)
    return ImageFont.load_default()

def fit(d, text, f, width):
    if d.textlength(text, font=f) <= width: return text
    while text and d.textlength(text + '…', font=f) > width: text = text[:-1]
    return text + '…'

def pill(d, x, y, text, f, fg, bg, outline=None, padx=14, h=34):
    w = d.textlength(text, font=f) + padx * 2
    d.rounded_rectangle((x, y, x + w, y + h), h // 2, fill=bg, outline=outline, width=2 if outline else 0)
    d.text((x + padx, y + (h - f.size) / 2 - 2), text, font=f, fill=fg)
    return x + w

def render(spec, out_png):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    pad = 56
    try:
        ic = Image.open(os.path.join(HERE, 'icon.png')).convert('RGBA').resize((56, 56))
        im.paste(ic, (pad, 52), ic)
    except Exception:
        pass
    d.text((pad + 72, 54), 'ADマインレーダー', font=font('Bold', 30), fill=FG)
    d.text((pad + 72, 92), '広告の「勝手にオン」を見つけるChrome拡張', font=font('Regular', 20), fill=SUB)
    d.text((pad, 150), '今週の地雷 更新リスト', font=font('Black', 60), fill=FG)
    items = spec['items']
    new_n = sum(1 for it in items if it.get('kind') == '新規')
    x = pad
    d.text((x, 232), spec['period'], font=font('Bold', 28), fill=ACC)
    x += d.textlength(spec['period'], font=font('Bold', 28)) + 24
    d.text((x, 236), f'新しい地雷 {new_n}件 ・ 更新 {len(items) - new_n}件', font=font('Medium', 24), fill=SUB)
    # 見方
    y = 290
    lx = pad
    for lab, txt in [('どこ', '媒体と画面の場所'), ('何が', '勝手に起きること'), ('初期', '最初の状態')]:
        lx = pill(d, lx, y, lab, font('Bold', 18), ACC, ACC_BG, h=30, padx=10) + 8
        d.text((lx, y + 3), txt, font=font('Regular', 18), fill=MUTED)
        lx += d.textlength(txt, font=font('Regular', 18)) + 26

    y = 340
    gap = 12
    avail = H - 120 - y
    n = min(len(items), 6)
    ch = min(150, (avail - gap * (n - 1)) // max(n, 1))
    cw = W - pad * 2
    for it in items[:n]:
        d.rounded_rectangle((pad, y, pad + cw, y + ch), 18, fill=CARD, outline=LINE, width=2)
        if it.get('kind') == '新規':
            d.rounded_rectangle((pad, y, pad + 8, y + ch), 4, fill=ACC)
        cx = pad + 28
        # 1行目：媒体・新規/更新・どこ
        nx = pill(d, cx, y + 16, PF.get(it['platform'], it['platform']), font('Bold', 18), FG, BG, h=30, padx=12) + 8
        if it.get('kind') == '新規':
            nx = pill(d, nx, y + 18, '新規', font('Bold', 18), (255, 255, 255), ACC, h=30, padx=12) + 12
        else:
            nx = pill(d, nx, y + 18, '更新', font('Bold', 18), SUB, CARD, outline=LINE, h=30, padx=12) + 12
        d.text((nx, y + 18), fit(d, it.get('where', ''), font('Medium', 21), pad + cw - 24 - nx), font=font('Medium', 21), fill=SUB)
        # 2行目：何が起きる（大きく）
        d.text((cx, y + 50), fit(d, it['title'], font('Black', 32), cw - 56), font=font('Black', 34), fill=FG)
        # 3行目：影響と初期状態
        fy = y + 96
        if it.get('default'):
            dx = pill(d, cx, fy, it['default'], font('Bold', 18), ACC, ACC_BG, h=30, padx=10) + 12
        else:
            dx = cx
        d.text((dx, fy + 3), fit(d, it.get('effect', ''), font('Regular', 19), pad + cw - 24 - dx), font=font('Regular', 19), fill=SUB)
        y += ch + gap
    if len(items) > n:
        d.text((pad, y), f'ほか {len(items) - n} 件はリプ欄のリンクから', font=font('Regular', 20), fill=MUTED)

    d.line((pad, H - 92, W - pad, H - 92), fill=LINE, width=2)
    d.text((pad, H - 70), '無料のChrome拡張で、管理画面のこの場所が光ります', font=font('Medium', 23), fill=FG)
    cr = '制作 @Shin_Adg'
    d.text((W - pad - d.textlength(cr, font=font('Bold', 23)), H - 70), cr, font=font('Bold', 23), fill=ACC)
    im.save(out_png)

def post_text(spec):
    lines = [f"【今週の広告の地雷 更新リスト】{spec['period']}", '',
             '管理画面で勝手にオンになる自動設定、今週はこれが増えました。', '']
    for it in spec['items'][:6]:
        lines.append(f"・{PF.get(it['platform'], it['platform'])}｜{it['short']}")
    lines += ['', 'どの画面のどこかは画像にまとめました。',
              '無料のChrome拡張「ADマインレーダー」なら、その場所が光って知らせます。',
              '役に立ったらリポスト、毎週の更新はフォローでチェックしてください。']
    reply = f"インストールはこちら（無料）\n{STORE}\n\n更新の詳しい記録\nhttps://github.com/shin-adsheet/ad-mine-radar/blob/main/CHANGELOG.md"
    return '\n'.join(lines), reply

if __name__ == '__main__':
    path = sys.argv[1]
    spec = json.load(open(path, encoding='utf-8'))
    base = path[:-5]
    render(spec, base + '.png')
    main, reply = post_text(spec)
    open(base + '.txt', 'w', encoding='utf-8').write('■ 本文（画像を添付）\n' + main + '\n\n■ 自分への返信（リプ欄）\n' + reply + '\n')
    print(base + '.png', len(main), '文字')
