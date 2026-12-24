"""需要カレンダーを作る：demand/data.json → demand/index.html
data.json の形：range（期間の表示）, lead（表紙の3行）, slides[{h2, cls(任意:dark), cards[ちょうど3件: venue,h3,time,note,cls(任意:yellow/light)]}]
スライドは2〜4枚。1枚18秒、表紙14秒。"""
import os,sys,json
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(H),'tools'))
from mk import card,cards,cover,build
d=json.load(open(os.path.join(H,'data.json'),encoding='utf-8'))
assert 2<=len(d['slides'])<=4 and all(len(s['cards'])==3 for s in d['slides']),'slides は2〜4枚、各3件'
S=[cover(14,d['range'],'今週の需要カレンダー',d['lead'])]
for s in d['slides']:
    S.append(cards(18,s['h2'],[card(c['venue'],c['h3'],c.get('time',''),c.get('note',''),c.get('cls','')) for c in s['cards']],cls=s.get('cls','')))
build('demand','今週の需要カレンダー（3画面用）','今週の<br>需要カレンダー',S)
