"""警告帯（雨・雪・大雨/雷・酷暑）。1画面用ページの <script id="wxalert-data">window.WX_ALERT={...}</script> が元データ。
info3/build.py がそれを3画面用に埋め込み、リポジトリ直下の alert.json にも書き出す（天気・需要などのページは alert.json を読む）。
date が今日（日本時間）と同じときだけ表示する。"""
import json,re
CLOUD='<path d="M30 70h62a18 18 0 0 0 0-36 26 26 0 0 0-50-6 20 20 0 0 0-12 42z" fill="#fff"/>'
ICONS={
 'rain':CLOUD+'<g stroke="#CFE3F7" stroke-width="7" stroke-linecap="round"><line x1="44" y1="80" x2="38" y2="94"/><line x1="64" y1="80" x2="58" y2="94"/><line x1="84" y1="80" x2="78" y2="94"/></g>',
 'snow':CLOUD+'<g fill="#E3EEF9"><circle cx="42" cy="86" r="7"/><circle cx="62" cy="90" r="7"/><circle cx="82" cy="86" r="7"/></g>',
 'heavy':CLOUD.replace('M30 70','M30 64').replace('a18 18','a18 18')+'<path d="M62 60 L50 80 H62 L54 96 L76 72 H64 L72 60Z" fill="#F2B705"/>',
 'heat':'<circle cx="52" cy="48" r="22" fill="#FFE08A"/>'+''.join('<line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#FFE08A" stroke-width="6" stroke-linecap="round"/>'%(52+31*c,48+31*s,52+41*c,48+41*s) for c,s in [(1,0),(.7,.7),(0,1),(-.7,.7),(-1,0),(-.7,-.7),(0,-1),(.7,-.7)])+'<rect x="94" y="16" width="14" height="56" rx="7" fill="#fff"/><circle cx="101" cy="80" r="13" fill="#fff"/><rect x="98" y="40" width="6" height="40" fill="#E0533D"/><circle cx="101" cy="80" r="8" fill="#E0533D"/>',
}
HOUR_ICONS={
 '晴':'<circle cx="60" cy="50" r="20" fill="#FFE08A"/>'+''.join('<line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#FFE08A" stroke-width="6" stroke-linecap="round"/>'%(60+29*c,50+29*s,60+39*c,50+39*s) for c,s in [(1,0),(.7,.7),(0,1),(-.7,.7),(-1,0),(-.7,-.7),(0,-1),(.7,-.7)]),
 '曇':CLOUD,
 '雨':CLOUD+'<g stroke="#CFE3F7" stroke-width="7" stroke-linecap="round"><line x1="44" y1="80" x2="38" y2="94"/><line x1="64" y1="80" x2="58" y2="94"/><line x1="84" y1="80" x2="78" y2="94"/></g>',
 '雪':CLOUD+'<g fill="#E3EEF9"><circle cx="42" cy="86" r="7"/><circle cx="62" cy="90" r="7"/><circle cx="82" cy="86" r="7"/></g>'}
COLORS={'rain':'#2F6FB5','snow':'#5A84B5','heavy':'#C0392B','heat':'#D35400'}
JS=r"""<script id="wxalert-render">/* 警告帯（毎日の更新で消さない・変えない） */(function(){
var IC=%(icons)s,HI=%(hicons)s,CO=%(colors)s;
function today(){var d=new Date(Date.now()+9*3600e3);return d.toISOString().slice(0,10)}
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function wk(w){w=String(w||'').replace(/くもり/g,'曇').replace(/晴れ/g,'晴');var m=w.match(/[雪雨曇晴]/);return m?m[0]:''}
function svg(body,s){return '<svg viewBox="0 0 120 100" width="'+s+'" height="'+Math.round(s*.83)+'" style="vertical-align:middle;flex:none">'+body+'</svg>'}
function chip(h,three,heat){var p=+h.p,c=+h.c,bg=heat?(c>=35?'#8E1B10':c>=30?'#B23A12':'rgba(255,255,255,.22)'):(p>=80?'#0B3D91':p>=50?'#1F5FB0':p>=30?'#5B8FCF':'rgba(255,255,255,.22)'),k=wk(h.w),v=heat?(h.c==null?'—':esc(h.c)+'℃'):(h.p==null?'—':esc(h.p)+'%%');
 return '<span style="display:inline-flex;align-items:center;gap:8px;margin:0 7px;padding:0 16px 0 10px;height:'+(three?72:56)+'px;border-radius:999px;background:'+bg+';font-weight:900">'+(k?svg(HI[k],three?60:46):'')+'<span>'+esc(h.t)+'</span><b style="font-size:1.12em">'+v+'</b></span>'}
function go(A){if(!A||!IC[A.type]||A.date!==today())return;var st=document.getElementById('stage');if(!st||document.getElementById('wxband'))return;
var w=st.offsetWidth||3840,three=w>=3000,h=three?96:84,fs=three?40:28,sp=three?170:115,d=document.createElement('div');d.id='wxband';
d.style.cssText='position:absolute;left:0;top:0;width:'+w+'px;height:'+h+'px;background:'+CO[A.type]+';color:#fff;z-index:50;box-shadow:0 5px 0 rgba(0,0,0,.15);overflow:hidden';
var head='<span style="display:inline-flex;align-items:center;gap:16px">'+svg(IC[A.type],three?80:62)+'<span style="font-size:1.15em">'+esc(A.title)+'</span>'+(A.sub?'<span style="font-size:.8em;opacity:.92">'+esc(A.sub)+'</span>':'')+'</span>';
var parts=[head];if(A.mid)parts.push(esc(A.mid));if(A.hours&&A.hours.length)parts.push('<span style="margin-right:6px">'+(A.type==='heat'?'時間帯別の気温':'時間帯別の降水確率')+'</span>'+A.hours.map(function(x){return chip(x,three,A.type==='heat')}).join(''));if(A.right)parts.push(esc(A.right));
var sep='<span style="margin:0 44px;opacity:.6">◆</span>',txt=parts.join(sep)+sep;
d.innerHTML='<div id="wxtk" style="position:absolute;top:0;left:0;height:'+h+'px;display:flex;align-items:center;white-space:nowrap;font-size:'+fs+'px;font-weight:900;will-change:transform"><span id="wxtk1" style="display:inline-flex;align-items:center">'+txt+'</span><span style="display:inline-flex;align-items:center">'+txt+'</span></div>';
st.appendChild(d);document.documentElement.className+=' wxalert';
var tk=document.getElementById('wxtk'),one=document.getElementById('wxtk1').offsetWidth||3000,x=w*0.6,last=null,raf=window.requestAnimationFrame||function(f){setTimeout(function(){f(Date.now())},33)};
/* 帯の端から端まで、右から左へ流す（テロップ） */function step(t){if(last==null)last=t;x-=Math.min(100,t-last)/1000*sp;last=t;if(x<-one)x+=one;tk.style.transform='translateX('+x+'px)';tk.style.webkitTransform='translateX('+x+'px)';raf(step)}
raf(step);}
if(window.WX_ALERT!==undefined){go(window.WX_ALERT)}else{try{var x=new XMLHttpRequest();x.open('GET','../alert.json?t='+Date.now());x.onload=function(){try{go(JSON.parse(x.responseText))}catch(e){}};x.send()}catch(e){}}
})();</script>"""
def snippet(): return JS%{'icons':json.dumps(ICONS),'hicons':json.dumps(HOUR_ICONS,ensure_ascii=False),'colors':json.dumps(COLORS)}
def extract(src):
    m=re.search(r'window\.WX_ALERT\s*=\s*(\{.*?\}|null)\s*;?\s*</script>',src,re.S)
    if not m or m.group(1)=='null': return None
    return json.loads(m.group(1))
