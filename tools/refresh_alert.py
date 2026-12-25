"""tools/alert.py を直したあと、各テンプレート・ページの警告帯の部品を最新に差し替える。python3 tools/refresh_alert.py"""
import os,re,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,os.path.join(ROOT,'tools'))
import alert
SN=alert.snippet()
for p in ['info3/template.html','tools/template.html','weather/template.html','health/index.html','info3/index.html','weather/index.html','demand/index.html','phrase/index.html']:
    f=os.path.join(ROOT,p)
    if not os.path.exists(f): continue
    s=open(f,encoding='utf-8').read()
    n=len(re.findall(r'<script id="wxalert-render">.*?</script>',s,flags=re.S))
    s=re.sub(r'<script id="wxalert-render">.*?</script>',lambda m:SN,s,flags=re.S)
    open(f,'w',encoding='utf-8').write(s);print(p,n)
