# Builds the Conductor's Companion home-screen version (pwa/) from the Claude version (index.html)
import os,re,shutil,hashlib
h=open('index.html',encoding='utf-8').read()
i=h.lower().find('<!doctype html>',1)
if i>0: h=h[i:h.rindex('</html>')+7]
HEAD='''<link rel="manifest" href="manifest.webmanifest">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="CBSH">
<meta name="theme-color" content="#6b2f3a">
<link rel="apple-touch-icon" href="cbsh-icon-180.png">
<style>#netpill{position:fixed;right:10px;bottom:10px;z-index:99;font:600 13px/1 system-ui,sans-serif;padding:8px 12px;border-radius:20px;background:#fff;border:1px solid #ddd;color:#555;box-shadow:0 2px 8px rgba(0,0,0,.12);pointer-events:none;transition:opacity .4s}#netpill i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:7px;background:#3a9a5b}#netpill.off i{background:#c8862a}#netpill.fade{opacity:0}</style>
'''
t=re.search(r'<title>[^<]*</title>',h).group(0); h=h.replace(t,t+'\n'+HEAD,1)
TAIL='''<div id="netpill" aria-live="polite"><i></i><span></span></div>
<script>(function(){var p=document.getElementById('netpill'),s=p.querySelector('span'),t=null;function show(){var on=navigator.onLine;p.classList.toggle('off',!on);s.textContent=on?'Online \\u00b7 up to date':'Offline mode \\u00b7 everything is saved on this iPad';p.classList.remove('fade');clearTimeout(t);if(on)t=setTimeout(function(){p.classList.add('fade')},4000);}addEventListener('online',show);addEventListener('offline',show);show();if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(function(){});})();</script>
'''
k=h.rindex('</body>');h=h[:k]+TAIL+h[k:]
# Safety check: home-screen settings must sit inside <head>, or Safari makes a plain bookmark instead of an app.
_e=re.search(r'</head\s*>',h,re.I)
for _k in ('apple-mobile-web-app-capable','rel="manifest"','apple-touch-icon'):
    assert _e and 0<=h.find(_k)<_e.start(), 'STOP: '+_k+' is missing or outside <head>; Safari will not install this as an app'
os.makedirs('pwa',exist_ok=True); open('pwa/index.html','w',encoding='utf-8').write(h)
ver=hashlib.sha1(h.encode()).hexdigest()[:10]
open('pwa/sw.js','w').write(open('tools/sw.template.js').read().replace('__VER__',ver))
for f in ('manifest.webmanifest','cbsh-icon-180.png','cbsh-icon-512.png','.nojekyll'):shutil.copy('tools/'+f,'pwa/'+f)
print('built',len(h)//1024,'KB cache',ver)
