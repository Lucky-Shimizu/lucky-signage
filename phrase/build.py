"""今日の接客ワード：phrase/pool.json の全日分を index.html に入れ、表示する日はページ側で決める（日本時間の日付で日替わり）。
自動更新の作業は不要。フレーズを足すときは pool.json に1日分（theme と3つ）を足して python3 phrase/build.py。"""
import os,sys,json
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(H),'tools'))
from mk import card,cards,cover,build
P=json.load(open(os.path.join(H,'pool.json'),encoding='utf-8'))
def ph(scene,ja,en,enr,ko,kor,zh,zhr,cls=''):
    return card(scene,ja,f'{en}<br><small>（{enr}）</small>',f'韓　{ko}（{kor}）<br>中　{zh}（{zhr}）',cls)
S=[cover(8,'外国のお客様へ','今日の接客ワード',['・毎日かわる3つのフレーズ','・英語・韓国語・中国語。カタカナの読みを参考に','・ゆっくり、はっきり伝えましょう'])]
for i,d in enumerate(P):
    S.append(cards(20,f'今日のテーマ：{d["theme"]}',[ph(*x,cls='yellow' if j==0 else '') for j,x in enumerate(d['p'])],extra=f' data-day="{i}"'))
N=len(P)
JS=("var SRC=[].slice.call(tpl.querySelectorAll('section.slide'));"
 f"(function(){{var N={N},d=Math.floor((Date.now()+9*3600e3)/864e5)%N;SRC=SRC.filter(function(s){{var a=s.getAttribute('data-day');return a==null||+a===d}})}})();")
def patch(t):
    old="var SRC=[].slice.call(tpl.querySelectorAll('section.slide'));"
    assert old in t;return t.replace(old,JS)
build('phrase','今日の接客ワード（3画面用）','外国のお客様へ<br>今日の接客ワード',S,patch=patch)
print('days',N)
