"""天気ページを作る：weather/data.json を template.html に入れて index.html を書く。
data.json の形：pub, pub2（発表時刻の表示）, today{label, hours[8件: t,w,p,mm,c], msg}, week[9日分: date,w,hi,lo,p,(hol)]"""
import os,sys,json
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(H),'tools'))
import theme
d=json.load(open(os.path.join(H,'data.json'),encoding='utf-8'))
assert len(d['today']['hours'])==8 and len(d['week'])==9,'hours は8件、week は9日分'
t=open(os.path.join(H,'template.html'),encoding='utf-8').read().replace('%%DATA%%',json.dumps(d,ensure_ascii=False))
open(os.path.join(H,'index.html'),'w',encoding='utf-8').write(theme.apply('weather',t));print('weather ok',d['week'][0]['date'])
