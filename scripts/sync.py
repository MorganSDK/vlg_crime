import json,re,datetime, pathlib, requests
from bs4 import BeautifulSoup
url='https://t.me/s/vlg_crime'
r=requests.get(url,timeout=30,headers={'User-Agent':'Mozilla/5.0'});r.raise_for_status()
s=BeautifulSoup(r.text,'html.parser');path=pathlib.Path('site/feed.json');old=json.loads(path.read_text());posts={p['id']:p for p in old['posts']};count=0
for m in s.select('.tgme_widget_message[data-post]'):
 id=m['data-post']; t=m.select_one('.tgme_widget_message_text'); dt=m.select_one('time'); photo=m.select_one('.tgme_widget_message_photo_wrap');
 if not t: continue
 txt=t.get_text('\n',strip=True); title=txt.split('\n')[0][:140]; low=txt.lower(); cat=next((c for c,words in [('ЖКХ',['водоснаб','отоплен','отключ','жкх']),('Происшествия',['дтп','пожар','задерж','полици']),('Транспорт',['дорог','трамва','автобус'])] if any(w in low for w in words)),'Общество'); image=''
 if photo:
  match=re.search(r"url\(['\"]?(https://[^)'\"]+)",photo.get('style',''));image=match.group(1) if match else ''
 posts[id]={'id':id,'title':title,'text':txt,'date':dt.get('datetime','') if dt else '', 'url':'https://t.me/'+id,'image':image,'category':cat};count+=1
if not count: raise RuntimeError('No public text posts found; existing feed preserved')
path.write_text(json.dumps({'updated':datetime.datetime.now(datetime.timezone.utc).isoformat(),'posts':sorted(posts.values(),key=lambda p:p['date'],reverse=True)[:300]},ensure_ascii=False,indent=2))
