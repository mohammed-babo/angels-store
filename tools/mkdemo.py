# Temporary helper while redesigning: builds demo/index.html (local-only copy) from index.html. Not shipped.
import re
s=open('index.html').read()
s=s.replace('<head>','<head>\n<base href="../">',1)
s=re.sub(r'<script src="config\.js\?v=\d+"></script>','<script src="demo/demo-config.js"></script>',s)
assert 'demo/demo-config.js' in s
open('demo/index.html','w').write(s)
