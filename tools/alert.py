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
COLORS={'rain':'#2F6FB5','snow':'#5A84B5','heavy':'#C0392B','heat':'#D35400'}
JS=r"""<script id="wxalert-render">/* 警告帯（毎日の更新で消さない・変えない） */(function(){
var IC=%(icons)s,CO=%(colors)s;
function today(){var d=new Date(Date.now()+9*3600e3);return d.toISOString().slice(0,10)}
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function go(A){if(!A||!IC[A.type]||A.date!==today())return;var st=document.getElementById('stage');if(!st||document.getElementById('wxband'))return;
var w=st.offsetWidth||3840,three=w>=3000,h=three?96:84,d=document.createElement('div');d.id='wxband';
d.style.cssText='position:absolute;left:0;top:0;width:'+w+'px;height:'+h+'px;background:'+CO[A.type]+';color:#fff;z-index:50;font-family:inherit;box-shadow:0 5px 0 rgba(0,0,0,.15);'+(three?'display:grid;grid-template-columns:repeat(3,1280px);align-items:center':'display:flex;align-items:center;gap:36px;padding:0 40px');
var ic='<svg viewBox="0 0 120 100" width="'+(three?84:66)+'" height="'+(three?70:55)+'" style="flex:none">'+IC[A.type]+'</svg>';
var t='<div style="display:flex;align-items:center;gap:18px;'+(three?'padding:0 46px':'')+'">'+ic+'<div><div style="font-size:'+(three?44:34)+'px;font-weight:900;line-height:1.1;white-space:nowrap">'+esc(A.title)+'</div><div style="font-size:'+(three?26:20)+'px;font-weight:700;opacity:.92;white-space:nowrap">'+esc(A.sub)+'</div></div></div>';
var m='<div style="'+(three?'padding:0 46px;':'')+'font-size:'+(three?38:26)+'px;font-weight:900;line-height:1.25">'+esc(A.mid)+'</div>';
var r='<div style="'+(three?'padding:0 46px;':'')+'font-size:'+(three?32:22)+'px;font-weight:700;line-height:1.3">'+esc(A.right)+'</div>';
d.innerHTML=t+m+r;st.appendChild(d);document.documentElement.className+=' wxalert';}
if(window.WX_ALERT!==undefined){go(window.WX_ALERT)}else{try{var x=new XMLHttpRequest();x.open('GET','../alert.json?t='+Date.now());x.onload=function(){try{go(JSON.parse(x.responseText))}catch(e){}};x.send()}catch(e){}}
})();</script>"""
def snippet(): return JS%{'icons':json.dumps(ICONS),'colors':json.dumps(COLORS)}
def extract(src):
    m=re.search(r'window\.WX_ALERT\s*=\s*(\{.*?\}|null)\s*;?\s*</script>',src,re.S)
    if not m or m.group(1)=='null': return None
    return json.loads(m.group(1))
