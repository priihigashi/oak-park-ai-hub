import urllib.request
u=open("ig_out/ana13/url.txt").read().strip()
open("ig_out/ana13/voz_ana_v11.mp3","wb").write(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=120).read())
