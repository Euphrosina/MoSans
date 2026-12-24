#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
render_specimen.py — 常规单栏基础字体样张（2 倍图 / sRGB PNG / 浅深各一版）

    python scripts/render_specimen.py 字体文件 --name 字体名 --version 0.1 \
        --license OFL-1.1 --out specimen

输出 <out>-light.png 与 <out>-dark.png。
逻辑画布宽 1000，渲染放大 2 倍 => 成品 2000 px；逻辑层不再乘二。
字体缺字符会跳过并在终端警告，字符集总览只列字体真正覆盖的字。
可选 --style contrast --font2 文件，生成「对照风 / 双栏对称」字重对照图。
"""
import argparse, math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageCms
from fontTools.ttLib import TTFont

SCALE = 2
LW = 1000                      # 逻辑宽度 -> 成品 2000 px
PAD = int(LW * 0.08)           # 安全边距 8%
CW = LW - 2 * PAD              # 内容宽
LINE = 1.45                    # 行距系数（1.4~1.5）
BASE_GRID = 16 * LINE          # 共用基线栅格
STEPS = [10, 12, 16, 24, 36, 48, 72]
THEMES = {
    'light': dict(bg='#FFFFFF', ink='#111111', note='#5A6068', hair='#8A9099'),
    'dark':  dict(bg='#0A0B0D', ink='#F2F3F5', note='#A8AEB8', hair='#8A9099'),
}
DATE = '2026-12-25'

# ---------- 内容（只用字体真实覆盖的字符） ----------
LATIN_UP = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
LATIN_LO = 'abcdefghijklmnopqrstuvwxyz'
DIGITS = '0123456789'
PUNCT = '.,:;!?-/()[]{}"\'«»&@#%*+=<>…·，。、：；！？（）「」『』《》—'
HAN = ('的一是在不了有人这中大为上个国我以要他时来用们生到作地于出就分对成会可主发年动同工也能下过子说产种面而方后多定行学法所民得经十三之进着等部度家电力里如水化高自二理起小物现实加量都两体制机当使点从业本去把性好应开它合还因由其些然前外天政四日那社义事平形相全表间样与关各重新线内数正心反你明看原又么利比或但质气第向道命此变条只没结解问意建月公无系军很情者最立代想已通并提直题党程展五果料象员革位入常文总次品式活设及管特件长求老头基资边流路级少图山统接知较将组见计别她手角期根论运农指几九区强放决西被干做必战先回则任取据处队南给色光门即保治北造百规热领七海口东导器压志世金增争济阶油思术极交受联什认六共权收证改清己美再采转更单风切打白教速花带安场身车例真务具万每目至达走积示议声报斗完类八离华名确才科张信')
TARGET = 'あいうえおかきくけこアイウエオカキクケコАБВГДЕЖЗИКЛМНОПРСТУФХЦЧШЩЭЮЯΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ'
PARA = ('字体排印是把无形的语言整理成有形的秩序。一套字体的价值，往往不在最大的标题里，而在一段不起眼的正文之中：'
        '字面的开敞程度、笔画端点的处理方式、中英文混排时的灰度、以及小字号下是否仍然清晰可辨。'
        'MoSans 采用 1000 单位的设计网格，五种静态字重从 Light 300 到 Bold 700，各自独立绘制轮廓，'
        '没有伪粗，也没有可变轴。字符集覆盖拉丁、中文、西里尔、希腊与日文假名，共 29636 个码位。'
        'The quick brown fox jumps over the lazy dog. 0123456789. '
        '在 16px 的正文尺寸下，行距取 1.45 倍，行宽控制在三十到四十五字之间，用来观察版面色是否均匀、行气是否连贯。')
STEPS_TEXT = {
    10: 'MoSans 字体排印 Typography 0123456789 天地玄黄宇宙洪荒',
    12: 'MoSans 字体排印 Typography 0123456789 天地玄黄',
    16: 'MoSans 字体排印 Typography 0123',
    24: 'MoSans 字体排印 0123',
    36: 'MoSans 字体 0123',
    48: 'MoSans 0123',
    72: 'MoSans',
}
DETAIL = ['A', '永', 'g']

def T(v): return int(round(v * SCALE))
def F(path, size): return ImageFont.truetype(path, T(size))
def snap(v): return int(round(v / BASE_GRID) * BASE_GRID)

def cmappath(path):
    return TTFont(path, lazy=True).getBestCmap()

def cwidth(f, ch):
    return f.getlength(ch) / SCALE

def text_at(d, x, y, s, f, fill, anchor='ls'):
    """x,y 为逻辑坐标，y 是基线"""
    d.text((T(x), T(y)), s, font=f, fill=fill, anchor=anchor)

def label(d, x, y, s, th, size=12):
    text_at(d, x, y, s, F(ARGS.font, size), th['note'])

def covered(chars, cmap):
    out, miss = [], []
    for c in chars:
        if ord(c) in cmap: out.append(c)
        else: miss.append(c)
    if miss:
        print('[warn] 字体缺字符，已跳过 %d 个: %s' % (len(miss), ''.join(sorted(set(miss)))[:120]), file=sys.stderr)
    return out

def wrap(s, f, maxw):
    """按实测字宽折行，中文行宽约 36 字（30~45 字）"""
    lines, cur, w = [], '', 0.0
    for c in s:
        cw = cwidth(f, c)
        if w + cw > maxw and cur:
            lines.append(cur); cur, w = '', 0.0
        cur += c; w += cw
    if cur: lines.append(cur)
    return lines

# ============ 区块高度与绘制 ============
def draw_header(d, th, y, meta):
    x = PAD
    label(d, x, y, 'OFFICIAL TYPEFACE SPECIMEN · 基础样张', th, 12)
    y = snap(y + 12 * LINE + 50.6 * 0.85)
    # 头部字号按 1.333 等比：16 / 21.3 / 28.4 / 37.9 / 50.6
    text_at(d, x, y, meta['name'], F(ARGS.font, 50.6), th['ink'])
    y = snap(y + 50.6 * LINE * 0.72)
    text_at(d, x, y, meta['sub'], F(ARGS.font, 21.3), th['ink'])
    y = snap(y + 21.3 * LINE)
    text_at(d, x, y, 'Version %s   ·   %s   ·   %s' % (meta['version'], meta['license'], DATE),
            F(ARGS.font, 16), th['ink'])
    return snap(y + 16 * LINE)

def draw_charset(d, th, y, cmap, meta):
    x = PAD
    label(d, x, y, '01 / 字符集总览  字符集按 em 框对齐 · 仅列字体真正覆盖的字', th, 12)
    y = snap(y + 12 * LINE)
    em, cellw, cellh = 26, 30, 26 * LINE
    groups = [('拉丁大写', LATIN_UP), ('拉丁小写', LATIN_LO), ('数字', DIGITS),
              ('标点', PUNCT), ('中文常用字', HAN), ('目标语言字符', TARGET)]
    f = F(ARGS.font, em)
    perrow = max(1, int(CW // cellw))
    gy = y
    for gname, chars in groups:
        cs = covered(chars, cmap)
        rows = math.ceil(len(cs) / perrow)
        label(d, x, gy, gname, th, 10)
        gy = snap(gy + 10 * LINE)
        for r in range(rows):
            base = gy + em * 1.02 + r * cellh
            for i, ch in enumerate(cs[r * perrow:(r + 1) * perrow]):
                text_at(d, x + i * cellw, base, ch, f, th['ink'])
        gy = snap(gy + rows * cellh + 10)
    return gy

def draw_steps(d, th, y, cmap):
    x = PAD
    label(d, x, y, '02 / 字号阶梯  10 · 12 · 16 · 24 · 36 · 48 · 72  行距 = 本字号 × 1.45', th, 12)
    y = snap(y + 12 * LINE)
    for s in STEPS:
        f = F(ARGS.font, s)
        txt = ''.join(c for c in STEPS_TEXT[s] if ord(c) in cmap)
        text_at(d, x, y, txt, f, th['ink'])
        # 标注：比所在正文低两级，且不低于 10，全部取自阶梯档位
        idx = STEPS.index(s)
        ls = STEPS[max(0, idx - 2)]
        tag = '%d px' % s
        tw = cwidth(F(ARGS.font, ls), tag)
        text_at(d, PAD + CW - tw, y, tag, F(ARGS.font, ls), th['note'])
        y = y + s * LINE
    return snap(y)

def draw_para(d, th, y, cmap):
    x = PAD
    label(d, x, y, '03 / 段落样本  行宽 30–45 字 · 16px · 行距 1.45', th, 12)
    y = snap(y + 12 * LINE)
    s, f = 16, F(ARGS.font, 16)
    txt = ''.join(c for c in PARA if ord(c) in cmap)
    for ln in wrap(txt, f, 36 * s):
        text_at(d, x, y, ln, f, th['ink'])
        y += s * LINE
    return snap(y)

def draw_detail(d, th, y, cmap, meta):
    x = PAD
    label(d, x, y, '04 / 细节特写  真实轮廓 · 非替代稿', th, 12)
    y = snap(y + 12 * LINE)
    SZ = 300                       # 展示字号：300 逻辑 px / 600 成品 px
    f = F(ARGS.font, SZ)
    xs = [PAD, PAD + 240, PAD + 560]
    top = y
    bbox = f.getbbox('A', anchor='ls')
    glyph_h = (bbox[3] - bbox[1]) / SCALE
    base = top + SZ * 0.88
    for i, ch in enumerate(DETAIL):
        if ord(ch) not in cmap: continue
        cx = xs[i]
        text_at(d, cx, base, ch, f, th['ink'])
        pts = [('字腔 / counter', 0.46, 0.45), ('收笔角度 / terminal', 0.78, 0.82),
               ('笔画端点 / stroke end', 0.14, 0.20)]
        pn, fx, fy = pts[i]
        px, py = cx + 200 * fx, top + SZ * fy
        ly = top + SZ + 46
        d.line([(T(px), T(py)), (T(cx + 4), T(ly - 6))], fill=th['hair'], width=T(0.8))
        d.ellipse([(T(px - 2.5), T(py - 2.5)), (T(px + 2.5), T(py + 2.5))], fill=th['hair'])
        label(d, cx, ly, pn, th, 12)
    y = snap(top + SZ + 90)
    cap = ('展示字号 300 逻辑 px / 600 成品 px；字身实测约 %.0f 逻辑 px / %.0f 成品 px，'
           '落在 200–400 逻辑 px 区间。标注 12px，取自字号阶梯标注档位。' % (glyph_h, glyph_h * SCALE))
    # 图注按 12px 折行
    ff = F(ARGS.font, 12)
    for ln in wrap(cap, ff, CW):
        label(d, x, y, ln, th, 12)
        y += 12 * LINE
    return snap(y)

def draw_ledger(d, th, y, meta):
    s = ('v%s · %s glyphs · %s · build mosans-%s-01'
         % (meta['version'], meta['glyphs'], meta['license'], DATE.replace('-', '')))
    label(d, PAD, y, s, th, 10)
    return snap(y + 10 * LINE)

def render(theme, meta, cmap, out):
    th = THEMES[theme]
    # 先在相同逻辑画布上量高（用离屏绘制，几何一致）
    probe = Image.new('RGB', (T(LW), T(6000)))
    pd = ImageDraw.Draw(probe)
    y = PAD
    y = draw_header(pd, th, y, meta); y = snap(y + BASE_GRID)
    y = draw_charset(pd, th, y, cmap, meta); y = snap(y + BASE_GRID)
    y = draw_steps(pd, th, y, cmap); y = snap(y + BASE_GRID)
    y = draw_para(pd, th, y, cmap); y = snap(y + BASE_GRID)
    y = draw_detail(pd, th, y, cmap, meta); y = snap(y + BASE_GRID)
    y = draw_ledger(pd, th, y, meta)
    H = snap(y + PAD)
    assert H <= 3240, '单段超过三屏，需分段'
    img = Image.new('RGB', (T(LW), T(H)), th['bg'])
    d = ImageDraw.Draw(img)
    y = PAD
    y = draw_header(d, th, y, meta); y = snap(y + BASE_GRID)
    y = draw_charset(d, th, y, cmap, meta); y = snap(y + BASE_GRID)
    y = draw_steps(d, th, y, cmap); y = snap(y + BASE_GRID)
    y = draw_para(d, th, y, cmap); y = snap(y + BASE_GRID)
    y = draw_detail(d, th, y, cmap, meta); y = snap(y + BASE_GRID)
    y = draw_ledger(d, th, y, meta)
    path = '%s-%s.png' % (out, theme)
    img.save(path, 'PNG', dpi=(144, 144), icc_profile=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes())
    print('%s  %dx%d px  (逻辑 %d×%d)' % (path, img.width, img.height, LW, H))
    return path

# ============ 对照风 / 双栏对称（辅助风格，仅两种主体版式） ============
def render_contrast(meta, cmap, cmap2, out):
    th = THEMES['light']
    colw = CW / 2.5            # 对照风：栏距 = 半个栏宽 => CW = 2*colw + colw/2
    gap = colw / 2
    f2 = ARGS.font2 or ARGS.font
    probe = Image.new('RGB', (T(LW), T(4000))); pd = ImageDraw.Draw(probe)
    def col(d, x, path, nm, cm, y):
        label(d, x, y, nm, th, 12); y = snap(y + 12 * LINE)
        for s in STEPS:
            f = F(path, s)
            txt = ''.join(c for c in STEPS_TEXT[s] if ord(c) in cm)
            # 栏内按栏宽裁短，保持左对齐同一基线
            while txt and f.getlength(txt) / SCALE > colw - 40: txt = txt[:-1]
            text_at(d, x, y, txt, f, th['ink'])
            y = y + s * LINE
        return snap(y)
    y0 = PAD
    label(pd, PAD, y0, 'OFFICIAL SPECIMEN · 对照风 / 双栏对称 · 字重对照', th, 12)
    y0 = snap(y0 + 12 * LINE + 50.6 * 0.85)
    text_at(pd, PAD, y0, meta['name'], F(ARGS.font, 50.6), th['ink'])
    y0 = snap(y0 + 50.6 * LINE * 0.72)
    text_at(pd, PAD, y0, 'Weight comparison · v%s · %s' % (meta['version'], DATE), F(ARGS.font, 16), th['ink'])
    y0 = snap(y0 + 16 * LINE + BASE_GRID)
    y = max(col(pd, PAD, ARGS.font, 'Light 300 · MoSans-Light.ttf', cmap, y0),
            col(pd, PAD + colw + gap, f2, 'Bold 700 · %s' % os.path.basename(f2), cmap2, y0))
    label(pd, PAD, snap(y + BASE_GRID),
          '两栏各自对齐本栏左边界与基线 · 栏距 = 半个栏宽(对照风专属) · 全部为真实轮廓', th, 10)
    H = snap(y + BASE_GRID + 10 * LINE + PAD)
    img = Image.new('RGB', (T(LW), T(H)), th['bg']); d = ImageDraw.Draw(img)
    y0 = PAD
    label(d, PAD, y0, 'OFFICIAL SPECIMEN · 对照风 / 双栏对称 · 字重对照', th, 12)
    y0 = snap(y0 + 12 * LINE + 50.6 * 0.85)
    text_at(d, PAD, y0, meta['name'], F(ARGS.font, 50.6), th['ink'])
    y0 = snap(y0 + 50.6 * LINE * 0.72)
    text_at(d, PAD, y0, 'Weight comparison · v%s · %s' % (meta['version'], DATE), F(ARGS.font, 16), th['ink'])
    y0 = snap(y0 + 16 * LINE + BASE_GRID)
    y = max(col(d, PAD, ARGS.font, 'Light 300 · MoSans-Light.ttf', cmap, y0),
            col(d, PAD + colw + gap, f2, 'Bold 700 · %s' % os.path.basename(f2), cmap2, y0))
    label(d, PAD, snap(y + BASE_GRID),
          '两栏各自对齐本栏左边界与基线 · 栏距 = 半个栏宽(对照风专属) · 全部为真实轮廓', th, 10)
    path = '%s-contrast.png' % out
    img.save(path, 'PNG', dpi=(144, 144), icc_profile=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes())
    print('%s  %dx%d px  (逻辑 %d×%d)' % (path, img.width, img.height, LW, H))

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('font')
    ap.add_argument('--name', default='MoSans')
    ap.add_argument('--version', default='1.000')
    ap.add_argument('--license', default='未随文件声明（fsType 8 · 可嵌入）')
    ap.add_argument('--out', default='specimen')
    ap.add_argument('--style', default='base', choices=['base', 'contrast'])
    ap.add_argument('--font2', default=None)
    ARGS = ap.parse_args()
    ft = TTFont(ARGS.font, lazy=True)
    cmap = ft.getBestCmap()
    meta = dict(name=ARGS.name, sub='Regular · 400 · ' + os.path.basename(ARGS.font),
                version=ARGS.version, license=ARGS.license, glyphs='%d' % ft['maxp'].numGlyphs)
    if ARGS.style == 'contrast':
        render_contrast(meta, cmap, TTFont(ARGS.font2 or ARGS.font, lazy=True).getBestCmap(), ARGS.out)
    else:
        render('light', meta, cmap, ARGS.out)
        render('dark', meta, cmap, ARGS.out)
