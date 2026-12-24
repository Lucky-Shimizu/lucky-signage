"""3画面ページの部品。tools/template.html を使って <name>/index.html を作り、tools/theme.py の見え方を当てる。"""
import os,re,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'tools'))
import theme
T=open(os.path.join(ROOT,'tools','template.html'),encoding='utf-8').read()
def card(venue,h3,time='',note='',cls=''):
    return f'<div class="card {cls}"><p class="venue">{venue}</p><h3>{h3}</h3>'+(f'<p class="time">{time}</p>' if time else '')+(f'<p class="note">{note}</p>' if note else '')+'</div>'
def cards(sec,h2,cs,cls='',src='',extra=''):
    return f'<section class="slide {cls}" data-sec="{sec}"{extra}><h2>{h2}</h2><div class="cards">{"".join(cs)}</div>'+(f'<p class="source">{src}</p>' if src else '')+'</section>'
def cover(sec,eyebrow,title,lines):
    return f'<section class="slide dark cover" data-sec="{sec}"><p class="eyebrow">{eyebrow}</p><h1 class="title">{title}</h1><p class="lead">'+'<br>'.join(lines)+'</p></section>'
def build(name,title,tag,slides,date='2099-12-31',patch=None):
    os.makedirs(os.path.join(ROOT,name),exist_ok=True)
    body=''.join(slides)
    t=T.replace('%%SLIDES%%',body).replace('%%DATE%%',date).replace('%%TITLE%%',title).replace('%%TAG%%',tag)
    if patch: t=patch(t)
    t=theme.apply(name,t)
    p=os.path.join(ROOT,name,'index.html');open(p,'w',encoding='utf-8').write(t)
    print(name,sum(int(x) for x in re.findall(r'data-sec="(\d+)"',body)),'s')
