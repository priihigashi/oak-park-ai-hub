"""Lê páginas públicas de contas de referência, sem gastar nada. Roda no COMPOSIO_REMOTE_BASH_TOOL (a rede do Claude não abre YouTube, TikTok nem Instagram).
python3 refs.py yt @canal ... | busca "termo" ... | tt usuario ... | ig usuario ... | vid ID ..."""
import urllib.request,urllib.parse,re,json,sys
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'en-US,en;q=0.9','Cookie':'CONSENT=YES+1; SOCS=CAI'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=15).read().decode('utf8','ignore')
def dados(h):
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S); return json.loads(m[1]) if m else {}
def walk(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield b
            yield from walk(b,k)
    elif isinstance(o,list):
        for x in o: yield from walk(x,k)
def txt(o): return '' if not o else (o.get('simpleText') or ''.join(r.get('text','') for r in o.get('runs',[])) or o.get('content',''))
def views(a):
    x=re.search(r', ([\d.,]+)( thousand| million| billion)? views',a)
    return float(x[1].replace(',',''))*{None:1,' thousand':1e3,' million':1e6,' billion':1e9}[x[2]] if x else 0
def shorts(d): return [((s.get('accessibilityText') or '').replace(' - play Short',''),next(walk(s,'videoId'),'')) for s in walk(d,'shortsLockupViewModel')]
def yt(h):
    d=dados(get(f'https://www.youtube.com/{h}/shorts?hl=en')); m=d.get('metadata',{}).get('channelMetadataRenderer',{}); o=['NOME '+m.get('title','')+' | '+m.get('description','')[:220].replace('\n',' ')]
    o.append('META '+' · '.join(dict.fromkeys(t['content'] for t in walk(d.get('header',{}),'text') if isinstance(t,dict) and t.get('content')))[:160]); L=shorts(d); v=sorted(views(a) for a,_ in L)
    if v: o.append(f'SHORTS lidos {len(v)} | mediana {v[len(v)//2]:,.0f} | maior {v[-1]:,.0f}')
    return o+['  novo: '+a[:115]+' | '+i for a,i in L[:5]]+['  TOP : '+a[:115]+' | '+i for a,i in sorted(L,key=lambda z:-views(z[0]))[:6]]
def busca(q):
    d=dados(get('https://www.youtube.com/results?hl=en&search_query='+urllib.parse.quote(q))); o=['CANAL '+txt(c.get('title'))+' | '+txt(c.get('videoCountText'))+' | '+txt(c.get('subscriberCountText')) for c in walk(d,'channelRenderer')]
    return (o+['SHORT '+a[:140]+' | '+i for a,i in dict.fromkeys(shorts(d))]+['VIDEO '+txt(v.get('title'))[:80]+' | '+txt(v.get('ownerText'))+' | '+txt(v.get('viewCountText'))+' | '+txt(v.get('lengthText'))+' | '+v.get('videoId','') for v in walk(d,'videoRenderer')])[:18]
def campos(t,ks): return {k:(re.search(r'"%s":\s*"?([^",}]{1,140})'%k,t) or [0,None])[1] for k in ks}
def tt(h): t=get('https://www.tiktok.com/@'+h); return [f'{len(t)} letras',str(campos(t,('nickname','followerCount','heartCount','videoCount','signature')))]
def ig(h): t=get(f'https://www.instagram.com/{h}/embed/').replace('\\"','"'); return [f'{len(t)} letras',str(campos(t,('followers_count','follower_count','posts_count','full_name','biography'))),'likes: '+str(re.findall(r'"edge_liked_by":\{"count":(\d+)',t)[:12])]
def vid(i): h=get('https://www.youtube.com/watch?hl=en&v='+i); return [str(campos(h,('ownerChannelName','publishDate','lengthSeconds'))),str([txt(x) for x in walk(dados(h),'viewCount') if isinstance(x,dict)][:2])]
def um(f,x):
    try: return x,f(x)
    except Exception as e: return x,['ERRO '+str(e)[:100]]
if __name__=='__main__':
    f=globals()[sys.argv[1]]
    for x,o in ThreadPoolExecutor(5).map(lambda x:um(f,x),sys.argv[2:]): print('##',x); print('\n'.join(o))
