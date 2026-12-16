import os,re,time,zipfile,requests
OUT='/workspace/data/hist'; os.makedirs(OUT,exist_ok=True)
PAIRS=['EURUSD','GBPUSD','USDJPY','XAUUSD','NSXUSD']
YEARS=list(range(2010,2026))
BASE='https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/%s/%d'
def field(n,h):
    m=re.search(r'name="%s"[^>]*value="([^"]*)"'%n,h); return m.group(1) if m else None
def one(s,pair,year):
    path=os.path.join(OUT,'%s_%d.zip'%(pair,year))
    if os.path.exists(path) and zipfile.is_zipfile(path): return 'skip',0
    url=BASE%(pair.lower(),year)
    for k in range(3):
        try:
            r=s.get(url,timeout=40)
            if r.status_code!=200 or 'file_down' not in r.text:
                time.sleep(2+2*k); continue
            d={f:field(f,r.text) for f in ('tk','date','datemonth','platform','timeframe','fxpair')}
            if not d['tk']: time.sleep(2+2*k); continue
            rr=s.post('https://www.histdata.com/get.php',data=d,headers={'Referer':url},timeout=120)
            if rr.content[:2]!=b'PK': time.sleep(2+2*k); continue
            tmp=path+'.part'; open(tmp,'wb').write(rr.content)
            if not zipfile.is_zipfile(tmp): os.remove(tmp); time.sleep(2); continue
            os.replace(tmp,path); return 'ok',len(rr.content)
        except Exception as e:
            time.sleep(2+2*k)
    return 'FAIL',0
s=requests.Session(); s.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64)'})
n=0
for p in PAIRS:
    for y in YEARS:
        st,sz=one(s,p,y)
        if st=='ok':
            n+=1; print(p,y,sz//1024,'KB',flush=True)
        elif st=='FAIL': print(p,y,'FAIL',flush=True)
        time.sleep(1.5)
print('fetched',n)
