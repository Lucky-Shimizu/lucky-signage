"""ページごとの見え方。apply(name,html) で <style id="theme"> を差し込む。T から名前を消すと元の紺と黄色に戻る。"""
import re,sys
ANIM='''.s.on .z{animation:%(k)s %(d)s both}.s.on .z:nth-child(2){animation-delay:%(g)s}.s.on .z:nth-child(3){animation-delay:calc(%(g)s * 2)}
@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
@keyframes fromR{from{opacity:0;transform:translateX(120px)}to{opacity:1;transform:none}}
@keyframes pop{from{opacity:0;transform:scale(.92)}to{opacity:1;transform:none}}
@keyframes wipe{from{clip-path:inset(0 100%% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes rise{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.s.on .z{animation:none!important}}'''
T={
 'phrase':(':root{--navy:#0E4D64;--light:#EEF6F7;--yellow:#FF6B5A;--soft:#A8D5DE;--grey:#41606A}'
   '.card .time small{font-size:30px;font-weight:500;opacity:.9}.card{border-left:14px dashed rgba(255,255,255,.28);border-radius:10px}.card.yellow{border-left-color:rgba(14,77,100,.35)}',
   dict(k='fromR',d='.7s cubic-bezier(.2,.8,.2,1)',g='.3s')),
 'voice':(':root{--navy:#1F3A5F;--light:#F2F6FB;--yellow:#3B7CD8;--soft:#C9DAF0;--grey:#4F6480;--hot:#3B7CD8}'
   '.card{border-radius:20px}.card .venue{color:#8FB7EC}.card.yellow h3,.card.yellow .venue,.card.yellow .note,.card.yellow .time{color:#fff}'
   '.card h3:before{content:"“";display:block;font-size:80px;line-height:.6;color:#3B7CD8}.card.yellow h3:before{color:#fff}.card.light h3:before{color:#3B7CD8}'
   '.card.light .venue{color:#3B7CD8}.eyebrow{color:#8FB7EC}section.s:nth-of-type(2) .card h3:before,section.s:nth-of-type(6) .card h3:before{display:none}',
   dict(k='pop',d='.9s ease-out',g='.35s')),
 'kasuhara':(':root{--navy:#121519;--light:#F2F2F2;--yellow:#E8453C;--soft:#B9BEC6;--grey:#50555C}'
   '.card{border-radius:0;border-top:10px solid var(--yellow)}.card.yellow{border-top-color:#121519}.card.yellow h3,.card.yellow .venue,.card.yellow .note,.card.yellow .time{color:#fff}.step{border-radius:0}',
   dict(k='wipe',d='.6s ease-out',g='.15s')),
 'health':(':root{--navy:#237A60;--light:#F3FAF6;--yellow:#FFC857;--soft:#D6F0E6;--grey:#4E6B62}'
   '.card{border-radius:30px}.s.dark{background:linear-gradient(160deg,#3BA37F,#237A60)}.card.light{border-color:#CFE9DE}',
   dict(k='rise',d='1.4s ease-out',g='.4s')),
 'jiko':(':root{--navy:#121519;--light:#F2F2F2;--yellow:#E8453C;--soft:#B9BEC6;--red:#E8453C}'
   '.pt{background:#E8453C;color:#fff;border-radius:0}.pt i{background:#121519;color:#E8453C}.pt .hd{color:#fff!important}'
   '.sc.hot h3{color:#FF7A70}.z .eyebrow{color:#E8453C}',
   dict(k='wipe',d='.6s ease-out',g='.15s')),
}
W=('#stage{background:linear-gradient(180deg,#D7EBFA,#F7FBFF 60%)}.day{border-radius:28px}'
   '.s.on .day{animation:drop .7s both}'+''.join(f'.s.on .zone:nth-child({z}) .day:nth-child({d}){{animation-delay:{((z-1)*3+d-1)*.12:.2f}s}}' for z in (1,2,3) for d in (1,2,3))+
   '.s.on .hcell{animation:drop .6s both}@keyframes drop{from{opacity:0;transform:translateY(-40px)}to{opacity:1;transform:none}}@media (prefers-reduced-motion:reduce){.s.on .day,.s.on .hcell{animation:none}}')

def apply(name,s):
    s=re.sub(r'<style id="theme">.*?</style>','',s,flags=re.S)
    css=W if name=='weather' else (T[name][0]+ANIM%T[name][1] if name in T else '')
    return s.replace('</head>',f'<style id="theme">{css}</style></head>',1) if css else s
