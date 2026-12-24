"""天気スライド（見出しが「天気」で始まる）のカードに天気アイコンを付ける。h3 の「晴・曇・雨・雪」から最大2つ（のち／→ で変化を表す）。"""
import re
C='<path d="M30 70h62a18 18 0 0 0 0-36 26 26 0 0 0-50-6 20 20 0 0 0-12 42z" fill="%s"/>'
SUN='<circle cx="60" cy="48" r="22" fill="#F2B705"/>'+''.join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#F2B705" stroke-width="6" stroke-linecap="round"/>'%(60+31*c,48+31*s,60+41*c,48+41*s) for c,s in [(1,0),(.707,.707),(0,1),(-.707,.707),(-1,0),(-.707,-.707),(0,-1),(.707,-.707)])
ICON={'晴':SUN,'曇':C%'#AEB6C2',
 '雨':C%'#8E98A8'+'<g stroke="#3B82C4" stroke-width="6" stroke-linecap="round"><line x1="44" y1="78" x2="38" y2="92"/><line x1="64" y1="78" x2="58" y2="92"/><line x1="84" y1="78" x2="78" y2="92"/></g>',
 '雪':C%'#9AA6B8'+'<g fill="#5A84B5"><circle cx="42" cy="84" r="6"/><circle cx="62" cy="88" r="6"/><circle cx="82" cy="84" r="6"/></g>'}
ARW='<svg viewBox="0 0 40 96" width="40" height="96" style="vertical-align:middle;margin:0 6px"><path d="M6 48h24M20 36l12 12-12 12" stroke="#8A93A8" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def svg(k): return '<svg viewBox="0 0 120 96" width="120" height="96" style="vertical-align:middle">'+ICON[k]+'</svg>'
def kinds(t):
    t=re.sub(r'<[^>]+>','',t).replace('くもり','曇').replace('晴れ','晴')
    out=[]
    for m in re.finditer(r'[晴曇雨雪]',t):
        if not out or out[-1]!=m.group(0): out.append(m.group(0))
    return out[:2]
def add(body):
    def sec(m):
        s=m.group(0)
        h2=re.search(r'<h2>(.*?)</h2>',s,re.S)
        if not h2 or not re.sub(r'<[^>]+>','',h2.group(1)).strip().startswith('天気') or 'class="wxi"' in s: return s
        def h3(mm):
            k=kinds(mm.group(1))
            if not k: return mm.group(0)
            ic=ARW.join(svg(x) for x in k)
            return '<div class="wxi" style="margin:4px 0 2px">'+ic+'</div>'+mm.group(0)
        return re.sub(r'<h3>(.*?)</h3>',h3,s,flags=re.S)
    return re.sub(r'<section\b.*?</section>',sec,body,flags=re.S)
