#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
老派杂志报纸剪报预览图
风格：编辑风（主）+ 纸样风（辅助），共两种
版式：标签轨（主体1）+ 反白块（主体2）+ 页脚台账（附加，合计三项）
      编辑风专属细线分栏：刊头上下细线、标签轨/内容竖分栏线、外框细线
浅底深字单版 + 反白块兼顾深浅反差检验；不加深色第二版
"""
import math, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageCms
from fontTools.ttLib import TTFont

SCALE=2; LW=1000; PAD=80; CW=LW-2*PAD; COL=CW/12
LX=PAD; RX=PAD+3*COL; RW=8*COL          # 标签轨 3 栏 / 正文 8 栏
LINE=1.45; STEPS=[10,12,16,24,36,48,72]
PAPER='#F5F1E8'; INK='#1A1917'; NOTE='#575249'; RULE='#A89F8C'; REV='#141414'
ICC=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
DATE='2026-12-25'
REG='/data/workspace/MoSans-Specimen/fonts/MoSans-Regular.ttf'
BOLD='/data/workspace/MoSans-Specimen/fonts/MoSans-Bold.ttf'
cmap=TTFont(REG,lazy=True).getBestCmap()
GLYPHS=TTFont(REG,lazy=True)['maxp'].numGlyphs

def T(v): return int(round(v*SCALE))
def F(p,s): return ImageFont.truetype(p,T(s))
def tw(f,s): return f.getlength(s)/SCALE
def at(d,x,y,s,f,c): d.text((T(x),T(y)),s,font=f,fill=c,anchor='ls')
def lab(d,x,y,s,f,c): at(d,x,y,s,f,c)
def snap(v): return v  # 标签轨按基线共用，不做栅格吸附（避免破坏行距）

LAT_U='ABCDEFGHIJKLMNOPQRSTUVWXYZ'; LAT_L='abcdefghijklmnopqrstuvwxyz'
DIG='0123456789'; PUN='.,:;!?-/()[]{}"\'«»&@#%*+=<>…·，。、：；！？（）「」『』《》—'
HAN=('的一是在不了有人这中大为上个国我以要他时来用们生到作地于出就分对成会可主发年动同工也能下过子说产种面而方后多定行学法所民得经十三之进着等部度家电力里如水化高自二理起小物现实加量都两体制机当使点从业本去把性好应开它合还因由其些然前外天政四日那社义事平形相全表间样')
TARG='あいうえおかきくけこアイウエオカキクケコАБВГДЕЖЗИКЛМНОПРСТУФХЦЧШЩЭЮЯΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ'
PARA=('字体排印是把无形的语言整理成有形的秩序。一套字体的价值，往往不在最大的标题里，而在一段不起眼的正文之中：'
 '字面的开敞程度、笔画端点的处理方式、中英文混排时的灰度、以及小字号下是否仍然清晰可辨。'
 'MoSans 采用 1000 单位的设计网格，五种静态字重从 Light 300 到 Bold 700，各自独立绘制轮廓，没有伪粗，也没有可变轴。'
 '字符集覆盖拉丁、中文、西里尔、希腊与日文假名，共 29636 个码位。The quick brown fox jumps over the lazy dog. 0123456789. '
 '在 16px 的正文尺寸下，行距取 1.45 倍，行宽控制在三十到四十五字之间，用来观察版面色是否均匀、行气是否连贯。')
STXT={10:'MoSans 字体排印 Typography 0123456789 天地玄黄宇宙洪荒',12:'MoSans 字体排印 Typography 0123456789 天地玄黄',
 16:'MoSans 字体排印 Typography 0123',24:'MoSans 字体排印 0123',36:'MoSans 字体 0123',48:'MoSans 0123',72:'MoSans'}

def cov(s):
    o=[c for c in s if ord(c) in cmap]
    m=set(s)-set(o)
    if m: print('[warn] 缺字跳过 %d: %s'%(len(m),''.join(sorted(m))[:80]),file=sys.stderr)
    return o
def wrap(s,f,w):
    L,cur,c= [], '',0.0
    for ch in s:
        cw=f.getlength(ch)/SCALE
        if c+cw>w and cur: L.append(cur);cur, c='',0.0
        cur+=ch;c+=cw
    if cur:L.append(cur)
    return L

def ruler(d,x1,x2,y,c=RULE,wd=0.8):
    d.line([(T(x1),T(y)),(T(x2),T(y))],fill=c,width=T(wd))
def vruler(d,x,y1,y2,c=RULE,wd=0.8):
    d.line([(T(x),T(y1)),(T(x),T(y2))],fill=c,width=T(wd))

# ---------- 头部（刊头 + 元数据，字号按 1.333 等比） ----------
def head(d,y):
    # 16 / 21.3 / 28.4 / 37.9 / 50.6 / 67.5
    lab(d,LX,y,'CLIPPING No. 07  ·  老派杂志报纸剪报预览',F(REG,16),NOTE); y+=16*LINE
    ruler(d,LX,LX+CW,y,INK,1.2); y+=10
    at(d,LX,y+50.6*0.82,'THE MoSans GAZETTE',F(BOLD,50.6),INK); y+=50.6*1.12
    at(d,LX,y+37.9*0.82,'一套字体，五种墨色',F(BOLD,37.9),INK); y+=37.9*1.38
    at(d,LX,y+21.3*0.82,'编辑风 · 纸样风：米白纸面、细线分栏、标签轨与反白块',F(REG,21.3),NOTE); y+=21.3*1.35
    ruler(d,LX,LX+CW,y,INK,1.2); y+=12+16*0.9
    at(d,LX,y+16*0.82,'MoSans  ·  Regular 400  ·  MoSans-Regular.ttf  （刊头用 Bold 700）',F(REG,16),INK); y+=16*1.30+12*0.85
    at(d,LX,y+12*0.82,'v1.000  ·  未随文件声明（fsType 8 · 可嵌入）  ·  2026-12-25  ·  Vol. XII / No. 304',F(REG,12),NOTE); y+=12*0.82+12*0.4+12*LINE
    return y+16*LINE

# ---------- 标签轨区块头 ----------
def block(d,y,num,zh,en,body_size):
    lab(d,LX,y,'%02d'%num,F(BOLD,28.4),INK); lab(d,LX,y+28.4*0.95,zh,F(REG,12),NOTE)
    lab(d,LX,y+28.4*0.95+12*LINE,en,F(REG,10),NOTE)
    return y

def charset(d,y):
    y=block(d,y,1,'字符集总览','CHARACTER SET',26)
    f=F(REG,26); em=26; cell=30; per=int(RW//cell); row=em*LINE
    g=[('拉丁大写',LAT_U),('拉丁小写',LAT_L),('数字',DIG),('标点',PUN),('中文常用字',HAN[:72]),('目标语言字符',TARG)]
    for nm,cs in g:
        c=cov(cs); n=math.ceil(len(c)/per)
        lab(d,RX,y,'%s  /  %d 字'%(nm,len(c)),F(REG,12),NOTE); y+=12*LINE
        for r in range(n):
            for i,ch in enumerate(c[r*per:(r+1)*per]): at(d,RX+i*cell,y+em*1.02,ch,f,INK)
            y+=row
        y+=14
    return y

def steps(d,y):
    y=block(d,y,2,'字号阶梯','TYPE SCALE',16)
    for i,s in enumerate(STEPS):
        f=F(REG,s); txt=''.join(c for c in STXT[s] if ord(c) in cmap)
        while txt and tw(f,txt)>RW-70: txt=txt[:-1]
        at(d,RX,y,txt,f,INK)
        ls=STEPS[max(0,i-2)]; tag='%d px'%s
        at(d,RX+RW-tw(F(REG,ls),tag),y,tag,F(REG,ls),NOTE)
        y+=s*LINE
    return y+6

def para(d,y):
    y=block(d,y,3,'段落样本','PARAGRAPH / 行宽 30–45 字',16)
    f=F(REG,16); txt=''.join(c for c in PARA if ord(c) in cmap)
    for ln in wrap(txt,f,35*16): at(d,RX,y,ln,f,INK); y+=16*LINE
    return y+6

def detail(d,y):
    y=block(d,y,4,'细节特写','DETAIL / 真实轮廓',16)
    SZ=300; f=F(REG,SZ); base=y+SZ*0.88; xs=[RX,RX+280]
    for i,ch in enumerate(['A','永']):
        if ord(ch) not in cmap: continue
        at(d,xs[i],base,ch,f,INK)
    # 三处标注：字腔、笔画端点（A）、收笔角度（永）
    marks=[(xs[0]+88,y+SZ*0.44,'字腔 / counter',0),
           (xs[0]+30,y+SZ*0.20,'笔画端点 / stroke end',1),
           (xs[1]+140,y+SZ*0.80,'收笔角度 / terminal',0)]
    for px,py,pn,slot in marks:
        ly=y+SZ+36+slot*12*LINE
        lx=min(px,RX+RW-170)
        d.line([(T(px),T(py)),(T(lx+4),T(ly-8))],fill=NOTE,width=T(0.8))
        d.ellipse([(T(px-2.5),T(py-2.5)),(T(px+2.5),T(py+2.5))],fill=NOTE)
        lab(d,lx,ly,pn,F(REG,12),NOTE)
    y=y+SZ+36+12*LINE*3
    cap='展示字号 300 逻辑 px / 600 成品 px；真实轮廓，非替代稿；标注 12px，取自字号阶梯标注档位。'
    for ln in wrap(cap,F(REG,12),RW): lab(d,RX,y,ln,F(REG,12),NOTE); y+=12*LINE
    return y+6

def reverse(d,y):
    # 反白块：块外左边与正文左边界对齐；10 / 12 各一行；块高 ≥ 3 行高
    h=3*12*LINE+16
    d.rectangle([(T(RX),T(y)),(T(RX+RW),T(y+h))],fill=REV)
    yy=y+12*LINE
    for s in (10,12):
        txt=''.join(c for c in STXT[s] if ord(c) in cmap)
        f=F(REG,s)
        while txt and tw(f,txt)>RW-24: txt=txt[:-1]
        at(d,RX+12,yy,txt,f,PAPER); yy+=s*LINE
    return y+h+16*LINE

def ledger(d,y):
    lab(d,LX,y,'v1.000 · %d glyphs · 未随文件声明（fsType 8 · 可嵌入） · build mosans-20261225-np01'%GLYPHS,F(REG,10),NOTE)
    return y+10*LINE

def build(probe=False):
    if probe:
        img=Image.new('RGB',(T(LW),T(6000)),PAPER); d=ImageDraw.Draw(img)
        y=PAD
        # 外框细线（编辑风专属结构线），框内再留内边距
        y=head(d,y); y+=16*LINE
        y=charset(d,y); y+=16*LINE
        y=steps(d,y); y+=16*LINE
        y=para(d,y); y+=16*LINE
        y=detail(d,y); y+=16*LINE
        y=reverse(d,y); y+=16*LINE
        y=ledger(d,y)
        return y+PAD
    H=build(True); assert H<=3240,'单段超过三屏: %d'%H
    img=Image.new('RGB',(T(LW),T(H)),PAPER); d=ImageDraw.Draw(img)
    # 极轻颗粒（缩略图不可见）：±2 灰度噪声
    a=np.asarray(img).astype(np.int16)
    a=np.clip(a+np.random.default_rng(7).integers(-2,3,size=a.shape[:2])[...,None],0,255).astype(np.uint8)
    img=Image.fromarray(a,'RGB'); d=ImageDraw.Draw(img)
    d.rectangle([(T(PAD-18),T(PAD-18)),(T(LW-PAD+18),T(H-PAD+18))],outline=RULE,width=T(0.9))
    vruler(d,RX-COL/3,PAD-10,H-PAD+10)
    y=PAD
    y=head(d,y); y+=16*LINE
    y=charset(d,y); y+=16*LINE
    y=steps(d,y); y+=16*LINE
    y=para(d,y); y+=16*LINE
    y=detail(d,y); y+=16*LINE
    y=reverse(d,y); y+=16*LINE
    y=ledger(d,y)
    return img,H

if __name__=='__main__':
    img,H=build()
    out='/data/workspace/specimen-newspaper.png'
    img.save(out,'PNG',dpi=(144,144),icc_profile=ICC)
    print(out,img.size,'逻辑 1000×%d'%H)
