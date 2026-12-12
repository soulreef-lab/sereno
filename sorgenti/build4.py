import re,base64,subprocess,sys
W='/home/claude/w/'; s=open('/home/claude/d/b_v10.html',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
r('maximum-scale=1.0, user-scalable=no"','maximum-scale=1.0, user-scalable=no, viewport-fit=cover, interactive-widget=resizes-content"')
i=s.index('    <!-- =================================================================== -->\n    <!-- OVERLAY ONBOARDING INIZIALE')
s=s[:i]+open(W+'landing.html').read().replace('@@SCENA@@',open(W+'scene.svg.html').read())+s[i:]
i=s.index('    // =========================================================================\n    // 1. ONBOARDING')
s=s[:i]+open(W+'landing.js').read()+s[i:]
import importlib.util as iu
sp=iu.spec_from_file_location('patch2',W+'patch2.py'); m2=iu.module_from_spec(sp); sp.loader.exec_module(m2); s=m2.applica(s)
sp=iu.spec_from_file_location('patch3',W+'patch3.py'); m3=iu.module_from_spec(sp); sp.loader.exec_module(m3); s=m3.applica(s)
sp=iu.spec_from_file_location('patch4',W+'patch4.py'); m4=iu.module_from_spec(sp); sp.loader.exec_module(m4); s=m4.applica(s)
sp=iu.spec_from_file_location('patch4b',W+'patch4b.py'); m5=iu.module_from_spec(sp); sp.loader.exec_module(m5); s=m5.applica(s)
# stile e caratteri dentro il file (niente rete)
m=re.search(r"  <script src=\"https://cdn\.tailwindcss\.com\"></script>\n  <script>\n    tailwind\.config = (\{.*?\});?\n  </script>\n",s,re.S); cfg=m.group(1); s=s.replace(m.group(0),'')
s,n=re.subn(r'  <link rel="preconnect"[^\n]*\n  <link rel="preconnect"[^\n]*\n  <link href="https://fonts\.googleapis[^\n]*\n','',s); assert n==1
F='/home/claude/tw/node_modules/@fontsource-variable/'; b=lambda p:base64.b64encode(open(F+p,'rb').read()).decode()
ff=''.join(f'@font-face{{font-family:"{n}";font-style:normal;font-display:swap;font-weight:{w};src:url(data:font/woff2;base64,{b(p)}) format("woff2")}}' for n,w,p in [('Fraunces','100 900','fraunces/files/fraunces-latin-opsz-normal.woff2'),('Plus Jakarta Sans','200 800','plus-jakarta-sans/files/plus-jakarta-sans-latin-wght-normal.woff2')])
open(W+'src.html','w',encoding='utf8').write(s)
open(W+'tw.config.js','w').write('const c='+cfg+';c.content=["/home/claude/w/src.html"];module.exports=c;')
open(W+'in.css','w').write('@tailwind base;@tailwind components;@tailwind utilities;')
subprocess.run(['/home/claude/tw/node_modules/.bin/tailwindcss','-c',W+'tw.config.js','-i',W+'in.css','-o',W+'out.css','--minify'],check=True,cwd='/home/claude/tw',stderr=subprocess.DEVNULL)
tw=open(W+'out.css').read()
h=s.index('</head>'); s=s[:h]+'  <style>'+ff+'</style>\n  <style>'+tw+'</style>\n  <style>\n'+open(W+'landing.css').read()+'  </style>\n'+s[h:]
open(W+'sereno4.html','w',encoding='utf8').write(s); print(len(s)//1024,'KB', 'http:',re.findall(r'https?://[^\s"`\']+',s)[:6])
