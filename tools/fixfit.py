"""表示領域の上1/3（9分割の上段3面）にぴったり収める。?fit=keep で比率を保った表示（パソコンでの確認用）。"""
import re,sys
NEW=("function fit(){var W=window.innerWidth||document.documentElement.clientWidth,H=window.innerHeight||document.documentElement.clientHeight,sx,sy;"
     "if(/[?&]fit=keep/.test(location.search)){sx=sy=Math.min(W/3840,H/720)}else{sx=W/3840;sy=H/3/720}"
     "stage.style.left='0';stage.style.top='0';stage.style.transform='scale('+sx+','+sy+')';stage.style.webkitTransform='scale('+sx+','+sy+')'}")
def patch(s):
    n=0
    s,k=re.subn(r"function fit\(\)\{[^\n]*?stage\.style\.top=[^}]*\}",lambda m:NEW,s);n+=k
    s,k=re.subn(r"const fit=\(\)=>\{[^\n]*?\};",lambda m:NEW,s);n+=k
    s=s.replace("new ResizeObserver(fit).observe(document.body);fit();","window.addEventListener('resize',fit);fit();")
    s=s.replace("#stage{position:absolute;left:50%;top:0;","#stage{position:absolute;left:0;top:0;")
    s=re.sub(r"(?<![-\w])inset:0(?=[;}])","top:0;right:0;bottom:0;left:0",s)
    return s,n
for p in sys.argv[1:]:
    s=open(p,encoding='utf-8').read();s,n=patch(s);open(p,'w',encoding='utf-8').write(s)
    print(p,'fit',n,'RO' if 'ResizeObserver' in s else '','inset' if re.search(r'(?<![-\w])inset:0',s) else '')
