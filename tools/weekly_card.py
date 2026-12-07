# 週1のX投稿用「地雷更新リスト」画像と投稿文を作る
# 使い方: python3 tools/weekly_card.py weekly/2026-12-07.json
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
BG = (17, 18, 20); CARD = (28, 29, 33); LINE = (48, 49, 54)
FG = (236, 236, 232); MUTED = (150, 150, 146); ACC = (255, 138, 36)
PF = {'google': 'Google', 'meta': 'Meta', 'tiktok': 'TikTok'}
STORE = 'https://chromewebstore.google.com/detail/ibnfkbigncaookcdopdclkoficggcikd'
HERE = os.path.dirname(os.path.abspath(__file__))

def font(w, s):
    for base in ['/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc', '/usr/share/fonts/noto-cjk/NotoSansCJK-%s.ttc']:
        p = base % w
        if os.path.exists(p): return ImageFont.truetype(p, s, index=0)
    return ImageFont.load_default()

def wrap(d, text, f, width):
    lines, cur = [], ''
    for ch in text:
        if d.textlength(cur + ch, font=f) > width:
            lines.append(cur); cur = ch
        else:
            cur += ch
    if cur: lines.append(cur)
    return lines

def render(spec, out_png):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    pad = 64
    try:
        ic = Image.open(os.path.join(HERE, 'icon.png')).convert('RGBA').resize((64, 64))
        im.paste(ic, (pad, 60), ic)
    except Exception:
        pass
    d.text((pad + 84, 62), 'ADマインレーダー', font=font('Bold', 34), fill=FG)
    d.text((pad + 84, 104), '広告の自動設定チェッカー', font=font('Regular', 22), fill=MUTED)
    d.text((pad, 170), '今週の地雷 更新リスト', font=font('Black', 64), fill=FG)
    d.text((pad, 254), spec['period'], font=font('Medium', 30), fill=ACC)

    items = spec['items']
    counts = {}
    for it in items: counts[it['platform']] = counts.get(it['platform'], 0) + 1
    new_n = sum(1 for it in items if it.get('kind') == '新規')
    # 数字のまとめ
    x = pad; y = 312
    stats = [('追加・更新', str(len(items)), True), ('新しい地雷', str(new_n), False)] + [(PF[k], str(v), False) for k, v in counts.items()]
    sw = (W - pad * 2 - 12 * (len(stats) - 1)) / len(stats)
    for label, num, big in stats:
        d.rounded_rectangle((x, y, x + sw, y + 112), 16, fill=CARD)
        d.text((x + 20, y + 12), num, font=font('Black', 52), fill=ACC if big else FG)
        d.text((x + 20, y + 76), label, font=font('Regular', 20), fill=MUTED)
        x += sw + 12

    # 項目カード
    y = 452
    shown = items[:6]
    drawn = 0
    for i, it in enumerate(shown):
        tf = font('Bold', 30); bf = font('Regular', 22)
        tl = wrap(d, it['title'], tf, W - pad * 2 - 180)[:2]
        bl = wrap(d, it.get('note', ''), bf, W - pad * 2 - 180)[:2]
        h = 22 + len(tl) * 40 + len(bl) * 32 + 18
        if y + h > H - 150: break
        d.rounded_rectangle((pad, y, W - pad, y + h), 16, fill=CARD)
        if it.get('kind') == '新規':
            d.rounded_rectangle((pad, y, pad + 6, y + h), 3, fill=ACC)
        # 媒体と種類
        d.rounded_rectangle((pad + 24, y + 24, pad + 124, y + 58), 17, outline=LINE, width=2)
        pf = PF.get(it['platform'], it['platform'])
        tw = d.textlength(pf, font=font('Medium', 20))
        d.text((pad + 74 - tw / 2, y + 28), pf, font=font('Medium', 20), fill=FG)
        kc = ACC if it.get('kind') == '新規' else MUTED
        kw = d.textlength(it.get('kind', '更新'), font=font('Bold', 20))
        d.text((pad + 74 - kw / 2, y + 66), it.get('kind', '更新'), font=font('Bold', 20), fill=kc)
        ty = y + 22
        for ln in tl:
            d.text((pad + 150, ty), ln, font=tf, fill=FG); ty += 40
        for ln in bl:
            d.text((pad + 150, ty + 2), ln, font=bf, fill=MUTED); ty += 32
        y += h + 12
        drawn += 1
    rest = len(items) - drawn
    if rest > 0:
        d.text((pad, y), f'ほか {rest} 件はリプ欄のリンクから', font=font('Regular', 22), fill=MUTED)

    # フッター
    d.line((pad, H - 96, W - pad, H - 96), fill=LINE, width=2)
    d.text((pad, H - 72), '無料のChrome拡張に、毎日自動で反映済み', font=font('Medium', 24), fill=FG)
    cr = '制作 @Shin_Adg'
    d.text((W - pad - d.textlength(cr, font=font('Bold', 24)), H - 72), cr, font=font('Bold', 24), fill=ACC)
    im.save(out_png)

def post_text(spec):
    lines = [f"【今週の広告の地雷 更新リスト】{spec['period']}", '',
             '管理画面で勝手にオンになる自動設定、今週はこれが増えました。', '']
    for it in spec['items'][:6]:
        lines.append(f"・{PF.get(it['platform'], it['platform'])}：{it['short']}")
    lines += ['', 'ADマインレーダー（無料のChrome拡張）には、もう反映済みです。',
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
