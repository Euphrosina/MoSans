#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字体对比卡 / 排版规范图（同类：Google Fonts specimen / Typewolf 对比 / 样册 / 设计系统 Typography 规范页）
主风格：对照风（两栏并置，栏距 = 半个栏宽，两侧都标名称）
版式：标签轨 + 反白块 + 页脚台账（合计三项，台账为附加）
单版出图：深色顶栏 + 反白块已兼顾浅/深底反差检验
英文固定 MoSans-Light.ttf；每行只换中文所用真实字体文件；中文一律正体，不强行斜切。
"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageCms
from fontTools.ttLib import TTFont

SCALE=2; LW=1200; PAD=96; CW=LW-2*PAD          # 逻辑 1200 -> 成品 2400 px
ICC=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
BG='#FFFFFF'; INK='#161514'; NOTE='#5A5650'; LIGHT_INK='#C9CDD4'; DARK='#141414'
CARD='#F5F5F3'; HAIR='#A9A59C'
STEPS=[10,12,16,24,36,48,72]; LINE=1.45; DATE='2026-12-25'
D='/data/workspace/MoSans-Specimen/fonts/'
FILES={'Light 300':'MoSans-Light.ttf','Regular 400':'MoSans-Regular.ttf',
 'Medium 500':'MoSans-Medium.ttf','Semibold 600':'MoSans-Semibold.ttf',
 'Bold 700':'MoSans-Bold.ttf','Regular QAlt':'MoSans-Regular-QAlt.ttf'}
F={k:os.path.join(D,v) for k,v in FILES.items()}
EN=F['Light 300']
cmap=TTFont(EN,lazy=True).getBestCmap(); GLYPHS=TTFont(EN,lazy=True)['maxp'].numGlyphs

# 标签轨 2 栏 / 对照风两栏
COL=CW/12; TRACK=2*COL                    # 168
CX=PAD+TRACK+COL/6                        # 280 内容左边界
COLW=(LW-PAD-CX)/2.5                      # 329.6
GAP=COLW/2                                # 164.8 对照风：栏距 = 半个栏宽
ENX=CX; ZHX=CX+COLW+GAP

def T(v): return int(round(v*SCALE))
def Fnt(p,s): return ImageFont.truetype(p,T(s))
def tw(f,s): return f.getlength(s)/SCALE
def at(d,x,y,s,f,c): d.text((T(x),T(y)),s,font=f,fill=c,anchor='ls')
def cov(s):
    m=[c for c in s if ord(c) not in cmap]
    if m: print('[warn] 缺字跳过:',''.join(sorted(set(m)))[:80],file=sys.stderr)
    return ''.join(c for c in s if ord(c) in cmap)

EN_TXT='Malaysia, Thailand'
ZH_TXT='出口许可涉及多国'
ROWS=[
 ('01','Regular 400','首选','灰度均匀，长正文最耐看','Regular 400'),
 ('02','Medium 500','最稳','比 Regular 重半级，中英混排不打架','Medium 500'),
 ('03','Light 300','偏轻','与英文同墨色，气质合，但压不住标题','Light 300'),
 ('04','Semibold 600','偏重','中文笔画密，同字号更黑，需降半级','Semibold 600'),
 ('05','Bold 700','过重','中文一粗就抢戏','Bold 700'),
 ('06','Regular QAlt','Q 变体','仅大写 Q 不同，中文字形与 01 一致','Regular QAlt'),
]
PARA=('特朗普政府宣布，对马来西亚、泰国、印尼、新加坡及巴西实施新的出口许可要求。'
      '版面以中文标题定调，英文副标压住节奏，注释段落用 Regular 400，行宽控制在三十到四十五字之间，'
      '用来看版面色与行气是否均匀。MoSans 无斜体与可变轴，副标不强行斜切。')
CHARSET='ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz 0123456789 .,:;!?-/()«»&@#% 出口许可新规涉及多国'

def wrap(s,f,w):
    L,cur,c=[],'',0.0
    for ch in s:
        cw=f.getlength(ch)/SCALE
        if c+cw>w and cur:
            if ch in '，。、：；！？）」』》.,:;!?-/）': cur+=ch; c+=cw; continue
            L.append(cur); cur,c='',0.0
        cur+=ch;c+=cw
    if cur:L.append(cur)
    return L

# ---------------- 区块 ----------------
def head(d,y):
    # 深色顶栏（色块满幅，文字在安全边距内）；字号 1.333 等比：16 / 21.3 / 28.4 / 37.9
    H=214
    d.rectangle([(0,0),(T(LW),T(H))],fill=DARK)
    at(d,PAD,y+37.9*0.82,'MoSans Light 300 × 中文',Fnt(F['Bold 700'],37.9),BG)
    y+=37.9*1.45
    at(d,PAD,y,'英文固定不动，每行只换中文所用字体文件；中文一律正体，不强行斜切',Fnt(EN,16),LIGHT_INK)
    y+=16*1.5
    at(d,PAD,y,'v1.000  ·  5 个静态字重 + QAlt  ·  无斜体 / 无可变轴  ·  2026-12-25',Fnt(EN,12),'#9BA0A8')
    return H+30

def sec_head(d,y,no,zh,en=''):
    at(d,PAD,y,'%s %s'%(no,zh),Fnt(F['Bold 700'],16),INK)
    return y+16*LINE

def mixrow(d,y,r):
    no,nm,ev,cmt,key=r
    # 标签轨：左侧编号 + 字体名 + 评价
    at(d,PAD,y,'%s'%no,Fnt(F['Bold 700'],16),INK)
    at(d,PAD+30,y,'MoSans %s（%s）'%(nm,ev),Fnt(EN,12),NOTE)
    at(d,PAD,y+12*LINE,'%s'%FILES[key],Fnt(EN,10),NOTE)
    # 右侧灰色短评（贴同一基线）
    at(d,ENX+COLW-tw(Fnt(EN,12),cmt),y,cmt,Fnt(EN,12),NOTE)
    y+=12*LINE+10
    # 对照风两栏：两侧标名称
    at(d,ENX,y,'EN / %s（固定）'%FILES['Light 300'],Fnt(EN,10),NOTE)
    at(d,ZHX,y,'ZH / %s'%FILES[key],Fnt(EN,10),NOTE)
    y+=10*LINE+4
    base=y+36*0.84
    at(d,ENX,base,EN_TXT,Fnt(EN,36),INK)
    at(d,ZHX,base,ZH_TXT,Fnt(F[key],33),INK)
    return y+36*1.12+30

def mix(d,y):
    y=sec_head(d,y,'①','混排实测：左为 MoSans Light 300（固定），右为中文（逐行换文件）')
    at(d,CX,y,'两栏各标文件名 · 栏距 = 半个栏宽（对照风专属）· 共用同一基线',Fnt(EN,12),NOTE)
    y+=12*LINE+14
    for r in ROWS: y=mixrow(d,y,r)
    return y+10

def appcard(d,y):
    y=sec_head(d,y,'②','落回剪报版式：中文标题 + 英文副标 + 中文注释')
    x=PAD+28; f=Fnt(F['Regular 400'],16)
    ls=wrap(cov(PARA),f,36*16)
    body=(28 + 36*1.18 + 30*1.22 + (10*LINE+16) + len(ls)*16*LINE + 12*LINE + 26)
    d.rectangle([(T(PAD),T(y)),(T(LW-PAD),T(y+body))],fill=CARD)
    yy=y+28
    at(d,x,yy+36*0.84,ZH_TXT,Fnt(F['Bold 700'],36),INK); yy+=36*1.18
    sub='export licence requirements for Malaysia, Thailand'
    at(d,x,yy+30*0.84,sub,Fnt(EN,30),INK); yy+=30*1.22
    at(d,x,yy+10*0.82,'无斜体文件：副标用 Light 300，不强行斜切 · 西文比中文大 9% 对齐视觉高度',Fnt(EN,10),NOTE)
    yy+=10*LINE+16
    for ln in ls:
        at(d,x,yy,ln,f,INK); yy+=16*LINE
    at(d,x,yy+12*LINE*0.6,'字符集抽样 / '+cov(CHARSET),Fnt(EN,12),NOTE)
    return y+body+26

def points(d,y):
    y=sec_head(d,y,'③','配比要点')
    for s in ['西文 Light 300 配中文 Regular 400；西文 36px 配中文 33px（西文放大约 9% 对齐视觉高度）',
              '行距留够、基线对齐、中文不上下浮动；中文笔画密，同字号更黑，用 Medium 需降半级',
              'Q 字形对照：Q（MoSans-Regular.ttf） / Q（MoSans-Regular-QAlt.ttf），差异仅 U+0051']:
        at(d,PAD,y,s,Fnt(EN,12),INK); y+=12*LINE
    return y+12

def qcompare(d,y):
    at(d,PAD,y,'Q',Fnt(F['Regular 400'],36),INK)
    at(d,PAD+60,y,'Q',Fnt(F['Regular QAlt'],36),INK)
    at(d,PAD+140,y,'STANDARD / QALT · 唯一差异 U+0051',Fnt(EN,10),NOTE)
    return y+36*1.15

def steps(d,y):
    y=sec_head(d,y,'④','字号阶梯：10 · 12 · 16 · 24 · 36 · 48 · 72（行距 = 本字号 × 1.45）')
    samples={10:'MoSans 字体排印 Typography 0123456789 天地玄黄宇宙洪荒',
      12:'MoSans 字体排印 Typography 0123456789 天地玄黄',16:'MoSans 字体排印 Typography 0123',
      24:'MoSans 字体排印 0123',36:'MoSans 字体 0123',48:'MoSans 0123',72:'MoSans'}
    for i,s in enumerate(STEPS):
        f=Fnt(EN,s); txt=cov(samples[s])
        while txt and tw(f,txt)>CW-120: txt=txt[:-1]
        at(d,PAD,y,txt,f,INK)
        ls=STEPS[max(0,i-2)]; tag='%d px'%s
        at(d,LW-PAD-tw(Fnt(EN,ls),tag),y,tag,Fnt(EN,ls),NOTE)
        y+=s*LINE
    return y+12

def reverse(d,y):
    h=3*12*LINE+22
    d.rectangle([(T(PAD),T(y)),(T(PAD+CW*0.72),T(y+h))],fill=DARK)
    yy=y+12*LINE
    for s in (10,12):
        txt=cov('MoSans 字体排印 Typography 0123456789 天地玄黄')
        f=Fnt(EN,s)
        while txt and tw(f,txt)>CW*0.72-24: txt=txt[:-1]
        at(d,PAD+12,yy,txt,f,LIGHT_INK); yy+=s*LINE
    at(d,PAD+12,y+h-10,'反白块 · 10 / 12 两档 · 块外左边与正文左边界对齐',Fnt(EN,10),'#9BA0A8')
    return y+h+20

def ledger(d,y):
    at(d,PAD,y,'v1.000 · %d glyphs · 未随文件声明（fsType 8 · 可嵌入） · build mosans-20261225-mix01'%GLYPHS,Fnt(EN,10),NOTE)
    return y+10*LINE

def build(probe=False):
    img=Image.new('RGB',(T(LW),T(3600 if probe else 10)),BG); d=ImageDraw.Draw(img)
    y=head(d,PAD)
    y+=18; y=mix(d,y)
    y+=14; y=appcard(d,y)
    y+=10; y=points(d,y)
    y+=6; y=qcompare(d,y)
    y+=16; y=steps(d,y)
    y+=12; y=reverse(d,y)
    y+=18; y=ledger(d,y)
    return y+PAD

if __name__=='__main__':
    H=build(True); assert H<=3240,'单段超过三屏: %d'%H
    img=Image.new('RGB',(T(LW),T(H)),BG); d=ImageDraw.Draw(img)
    y=head(d,PAD)
    y+=18; y=mix(d,y)
    y+=14; y=appcard(d,y)
    y+=10; y=points(d,y)
    y+=6; y=qcompare(d,y)
    y+=16; y=steps(d,y)
    y+=12; y=reverse(d,y)
    y+=18; y=ledger(d,y)
    out='/data/workspace/specimen-mixcard.png'
    img.save(out,'PNG',dpi=(144,144),icc_profile=ICC)
    print(out,img.size,'逻辑 %d×%d'%(LW,H))
