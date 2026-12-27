"""Create standalone browser demo from deterministic snapshot."""
import json
from pathlib import Path
from growthledger.model import generate,summarize,CHANNELS
from growthledger.risk import risk_demo
c,t=generate()
views={}
for ch in ['All']+CHANNELS:
    for region in ['All','Central','Western','Eastern','Other']:
        subset=c[(c.channel==ch) if ch!='All' else c.id.notna()]
        if region!='All': subset=subset[subset.region==region]
        views[ch+'|'+region]=summarize(subset,t[t.id.isin(subset.id)])
payload=json.dumps({'views':views,'risk':risk_demo(c,t)},allow_nan=False,separators=(',',':'))
html=Path('web/index.html').read_text()
offline=Path('web/offline.js').read_text()
html=html.replace('async function api(path,opts){','async function onlineApi(path,opts){',1)
html=html.replace('load();\n</script>','const SNAPSHOT='+payload+';\n'+offline+'\nload();\n</script>')
Path('index.html').write_text(html)
