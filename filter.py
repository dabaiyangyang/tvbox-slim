import json, urllib.request
URL="https://raw.githubusercontent.com/Lightconer/tvbox-source/main/tvbox.json"
KEEP=['玩偶哥哥','厂长资源','低端影视','哔嘀影视','360影视','快看影视','荐片','Ikanbot','光速','红牛','量子','AGE动漫','秒播','花卷','木偶','豆瓣[js]','本地视频']
d=json.loads(urllib.request.urlopen(URL,timeout=60).read())
seen=set(); sites=[]
for k in KEEP:
    for s in d.get('sites',[]):
        if k in s.get('name','') and s['name'] not in seen:
            sites.append(s); seen.add(s['name']); break
out={kk:v for kk,v in d.items() if kk not in ('sites','last_updated','upstream_count','source_count')}
out['sites']=sites
json.dump(out,open('tvbox.json','w'),ensure_ascii=False,indent=1)
print(len(sites))
