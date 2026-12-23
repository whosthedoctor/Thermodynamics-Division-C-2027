"""Render build/MANUAL.md to PDF (simple Markdown subset) with reportlab."""
import re, sys, os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, KeepTogether, ListFlowable, ListItem, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import matplotlib
fd=os.path.join(os.path.dirname(matplotlib.__file__),'mpl-data','fonts','ttf')
pdfmetrics.registerFont(TTFont('DV',os.path.join(fd,'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('DVB',os.path.join(fd,'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFont(TTFont('DVI',os.path.join(fd,'DejaVuSans-Oblique.ttf')))
pdfmetrics.registerFont(TTFont('DVM',os.path.join(fd,'DejaVuSansMono.ttf')))
from reportlab.lib.fonts import addMapping
addMapping('DV',0,0,'DV'); addMapping('DV',1,0,'DVB'); addMapping('DV',0,1,'DVI'); addMapping('DV',1,1,'DVB')
src,out=sys.argv[1],sys.argv[2]; base=os.path.dirname(os.path.abspath(src))
ss=getSampleStyleSheet()
B=ParagraphStyle('b',parent=ss['BodyText'],fontName='DV',fontSize=9.6,leading=13.2,spaceAfter=4)
H1=ParagraphStyle('h1',parent=B,fontName='DVB',fontSize=18,leading=22,spaceAfter=8)
H2=ParagraphStyle('h2',parent=B,fontName='DVB',fontSize=13,leading=16,spaceBefore=10,spaceAfter=5,textColor=colors.HexColor('#1f4e79'),keepWithNext=1)
TC=ParagraphStyle('tc',parent=B,fontSize=8.4,leading=10.4,spaceAfter=0)
def inl(t):
    t=t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t=re.sub(r'`(.+?)`',r'<font face="DVM" size="8.6">\1</font>',t)
    t=t.replace('[ ]','\u2610')
    return t
lines=open(src).read().split('\n'); story=[]; i=0
W=letter[0]-1.5*inch
def img(path,alt):
    from PIL import Image as PI
    im=PI.open(path); w,h=im.size; ww=W; hh=ww*h/w
    if hh>4.6*inch: hh=4.6*inch; ww=hh*w/h
    return KeepTogether([Image(path,ww,hh),Paragraph('<i>'+inl(alt)+'</i>',ParagraphStyle('cap',parent=B,fontSize=8,textColor=colors.grey,alignment=1))])
while i<len(lines):
    L=lines[i]
    if L.strip()=='<!-- pagebreak -->': story.append(PageBreak()); i+=1; continue
    if L.startswith('# '): story.append(Paragraph(inl(L[2:]),H1)); i+=1; continue
    if L.startswith('## '):
        # keep heading with following block
        story.append(Paragraph(inl(L[3:]),H2)); i+=1; continue
    m=re.match(r'!\[(.*)\]\((.*)\)',L)
    if m: story.append(img(os.path.join(base,m.group(2)),m.group(1))); story.append(Spacer(1,6)); i+=1; continue
    if L.startswith('|'):
        rows=[]
        while i<len(lines) and lines[i].startswith('|'):
            cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
            if not all(re.fullmatch(r'-+:?',c) for c in cells): rows.append(cells)
            i+=1
        data=[[Paragraph(inl(c),TC) for c in r] for r in rows]
        n=len(rows[0]); 
        if n==5: cw=[0.45*inch,3.6*inch,0.4*inch,0.75*inch,W-5.2*inch]
        else: cw=[W/n]*n
        t=Table(data,colWidths=cw,repeatRows=1)
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dde8f3')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#999999')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
        story.append(t); story.append(Spacer(1,6)); continue
    if re.match(r'^(\d+\.|-) ',L):
        if L.startswith('- [ ]'):
            while i<len(lines) and lines[i].startswith('- [ ]'):
                story.append(Paragraph('\u2610&nbsp;&nbsp;'+inl(lines[i][6:]),ParagraphStyle('ck',parent=B,leftIndent=16,firstLineIndent=-12))); i+=1
            continue
        items=[]; num=L[0].isdigit()
        while i<len(lines) and re.match(r'^(\d+\.|-) ',lines[i]):
            txt=re.sub(r'^(\d+\.|-) ','',lines[i]); items.append(ListItem(Paragraph(inl(txt),B),leftIndent=14)); i+=1
        story.append(ListFlowable(items,bulletType='1',bulletFormat='%s.',bulletFontName='DV',bulletFontSize=9,leftIndent=14,start='1' if num else None) if num else ListFlowable(items,bulletType='bullet',start='•',bulletFontName='DV',leftIndent=14))
        continue
    if L.strip()=='': i+=1; continue
    para=[L]; i+=1
    while i<len(lines) and lines[i].strip() and not re.match(r'^(#|\||!\[|\d+\. |- )',lines[i]): para.append(lines[i]); i+=1
    txt=' '.join(para)
    st=ParagraphStyle('kb',parent=B,keepWithNext=1) if re.fullmatch(r'\*\*.+\*\*',txt.strip()) else B
    story.append(Paragraph(inl(txt),st))
def foot(c,d):
    c.saveState(); c.setFont('DV',7.5); c.setFillColor(colors.grey)
    c.drawString(0.75*inch,0.5*inch,'Thermodynamics C 2027 — v2.1 build manual (2026-12-23)'); c.drawRightString(letter[0]-0.75*inch,0.5*inch,'page %d'%d.page); c.restoreState()
doc=SimpleDocTemplate(out,pagesize=letter,leftMargin=0.75*inch,rightMargin=0.75*inch,topMargin=0.7*inch,bottomMargin=0.75*inch,title='Thermodynamics C 2027 — Build Manual (v2.1)',author='whosthedoctor')
doc.build(story,onFirstPage=foot,onLaterPages=foot)
