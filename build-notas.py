# Genera notas/index.html a partir de index.html (mismo programa, otro disfraz).
import re,json,os
s=open('index.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
R('<html lang="es">','<html lang="es" data-d="notas">')
R('<head>\n','<head>\n<base href="../">\n')
R('<meta name="theme-color" content="#0a0a0c">','<meta name="theme-color" content="#f2f2f7">')
R('content="Calculadora">','content="Notas">')
R('<link rel="manifest" href="manifest.webmanifest">','<link rel="manifest" href="notas/manifest.webmanifest">')
R('<link rel="icon" href="icon-192.png" type="image/png">','<link rel="icon" href="notas/icon-192.png" type="image/png">')
R('<link rel="apple-touch-icon" href="icon-180.png">','<link rel="apple-touch-icon" href="notas/icon-180.png">')
R('<title>Calculadora</title>','<title>Notas</title>')
R('<meta name="apple-mobile-web-app-status-bar-style" content="black">','<meta name="apple-mobile-web-app-status-bar-style" content="default">')
os.makedirs('notas',exist_ok=True)
open('notas/index.html','w',encoding='utf-8').write(s)
json.dump({"name":"Notas","short_name":"Notas","id":"./","start_url":"./","scope":"./","display":"standalone","background_color":"#f2f2f7","theme_color":"#f2f2f7",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]},
 open('notas/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
print('notas ok')
