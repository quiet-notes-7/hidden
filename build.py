# Prepara index.html (política de seguridad con la huella del script) y genera notas/.
import re,hashlib,base64,subprocess
p='index.html';s=open(p,encoding='utf-8').read()
a=s.index('<script>')+len('<script>');b=s.index('</script>',a)
h=base64.b64encode(hashlib.sha256(s[a:b].encode('utf-8')).digest()).decode()
csp=("default-src 'none'; script-src 'sha256-"+h+"'; style-src 'unsafe-inline'; img-src 'self' blob: data:; media-src blob:; "
     "connect-src 'self' https://ntfy.sh; manifest-src 'self'; base-uri 'self'; form-action 'none'; object-src 'none'; frame-src 'none'; worker-src 'none'")
s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','<meta http-equiv="Content-Security-Policy" content="'+csp+'">',s,count=1)
open(p,'w',encoding='utf-8').write(s)
print('csp ok')
subprocess.run(['python3','build-notas.py'],check=True)
