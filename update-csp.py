import re,hashlib,base64,pathlib
p=pathlib.Path(__file__).with_name('index.html');s=p.read_text(encoding='utf-8')
h=lambda t:"'sha256-"+base64.b64encode(hashlib.sha256(t.encode()).digest()).decode()+"'"
js=re.search(r'<script>(.*?)</script>',s,re.S)[1];css=re.search(r'<style>(.*?)</style>',s,re.S)[1]
s=re.sub(r"script-src 'self' 'sha256-[^']+'",lambda m:"script-src 'self' "+h(js),s)
s=re.sub(r"style-src 'sha256-[^']+'",lambda m:"style-src "+h(css),s)
p.write_text(s,encoding='utf-8');print('CSP updated')
