"""1画面用「本日の情報共有」のindex.htmlから、3画面用 info3/index.html を作る。
使い方（リポジトリのルートで）: python3 info3/build.py <1画面用index.htmlのパス>
info3/template.html は編集しないこと。
GO配車データのスライドは自動で外し、全体の秒数は1画面用と同じに保つ。"""
import re,sys,os
here=os.path.dirname(os.path.abspath(__file__))
s=open(sys.argv[1],encoding='utf-8').read()
a=s.index('<div id="stage">')+len('<div id="stage">'); b=s.index('<div id="bar">')
body=s[a:b].strip(); body=body[:body.rfind('</div>')]
# GO配車データのスライドは3画面用には載せない。外した秒数は残りのスライドに均等に足し、全体の放映時間は変えない
secs=re.findall(r'<section\b.*?</section>',body,flags=re.S)
keep=[x for x in secs if 'GO配車データ' not in (re.search(r'<h2>(.*?)</h2>',x,re.S) or [None,''])[1]]
gone=sum(int(re.search(r'data-sec="(\d+)"',x).group(1)) for x in secs if x not in keep)
if gone and keep:
    q,r=divmod(gone,len(keep))
    keep=[re.sub(r'data-sec="(\d+)"',lambda m,k=k:'data-sec="%d"'%(int(m.group(1))+q+(1 if k<r else 0)),x,count=1) for k,x in enumerate(keep)]
body='\n'.join(keep).replace('GO配車データ／','').replace('GO配車データ・','')
sys.path.insert(0,os.path.join(os.path.dirname(here),'tools'))
import wxicon,alert,json
A=alert.extract(s)  # 警告帯（1画面用の window.WX_ALERT）
open(os.path.join(os.path.dirname(here),'alert.json'),'w',encoding='utf-8').write(json.dumps(A or {'type':'none'},ensure_ascii=False))
body=wxicon.add(body)  # 天気スライドにアイコン
total=sum(int(x) for x in re.findall(r'data-sec="(\d+)"',body))
date=re.search(r"CONTENT_DATE='(\d{4}-\d{2}-\d{2})'",s).group(1)
t=open(os.path.join(here,'template.html'),encoding='utf-8').read().replace('%%SLIDES%%',body).replace('%%DATE%%',date).replace('%%ALERT%%',json.dumps(A,ensure_ascii=False) if A else 'null')
open(os.path.join(here,'index.html'),'w',encoding='utf-8').write(t)
print('OK',date,'slides',body.count('<section'),'total',total,'s','alert',(A or {}).get('type','none'))
