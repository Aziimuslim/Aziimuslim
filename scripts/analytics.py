import os,json,urllib.request,datetime,html,math
from pathlib import Path
U=os.environ['PROFILE_USER']; T=os.environ['STATS_TOKEN']; now=datetime.datetime.now(datetime.timezone.utc)
def api(url, data=None):
    req=urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers={'Authorization':'Bearer '+T,'Accept':'application/vnd.github+json','Content-Type':'application/json','User-Agent':'AsiaCamp-Code'})
    with urllib.request.urlopen(req,timeout=60) as r: return json.load(r)
def gql(q, **v):
    r=api('https://api.github.com/graphql',{'query':q,'variables':v})
    if r.get('errors'): raise RuntimeError(str(r['errors']))
    return r['data']['user']
q='''query($login:String!){user(login:$login){contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}} followers{totalCount}}}'''
def render(user,repos,languages,stamp):
    c=user['contributionsCollection']; cal=c['contributionCalendar']; days=[d for w in cal['weeks'] for d in w['contributionDays']]; active=sum(d['contributionCount']>0 for d in days); streak=0; longest=0
    for d in days:
        streak=streak+1 if d['contributionCount'] else 0; longest=max(longest,streak)
    def esc(s): return html.escape(str(s))
    def text(x,y,s,size=18,color='#e6f5fa',weight=400): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{esc(s)}</text>'
    def rect(x,y,w,h,fill,stroke='none',r=12): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
    def base(h): return f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" font-family="Verdana, sans-serif"><defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#07131e"/><stop offset="1" stop-color="#103347"/></linearGradient><linearGradient id="edge"><stop stop-color="#efc36a"/><stop offset=".5" stop-color="#20d9f5"/><stop offset="1" stop-color="#efc36a"/></linearGradient></defs>'+rect(2,2,1196,h-4,'url(#bg)','url(#edge)',20)
    gold='#f3c86c'; cyan='#59e4f4'; a=base(320)+text(32,43,'ASIACAMP CODE  /  GITHUB ANALYTICS',25,gold,700)
    metrics=[('Public stars',sum(r['stargazers_count'] for r in repos)),('Commits (1 year)',c['totalCommitContributions']),('Pull requests (1 year)',c['totalPullRequestContributions']),('Issues (1 year)',c['totalIssueContributions']),('Public repositories',len(repos)),('Followers',user['followers']['totalCount'])]
    for i,(label,n) in enumerate(metrics):
        x=32+(i%2)*270;y=65+(i//2)*70;a+=rect(x,y,255,60,'#0b2331','#24576a')+text(x+12,y+23,label,15,cyan)+text(x+12,y+48,n,23,gold,700)
    a+=text(600,83,'PUBLIC REPOSITORY LANGUAGES',19,gold,700)
    total=sum(languages.values()); top=sorted(languages.items(),key=lambda p:-p[1])[:5]; other=total-sum(v for _,v in top)
    if other: top.append(('Other',other))
    colors=['#22d3ee','#f3c86c','#8b8cf8','#ec80ba','#4ade80','#8195ad']; x=600
    for i,(name,v) in enumerate(top):
        w=560*v/total;a+=rect(x,100,w,14,colors[i],r=0);x+=w
        yy=145+i*22;a+=rect(600,yy-12,12,12,colors[i],r=3)+text(622,yy,name,15)+text(1040,yy,f'{v/total:.1%}',15)
    if not total:a+=text(600,145,'No language data',18)
    a+=text(32,300,'Updated UTC: '+stamp+'  |  GitHub API',13,'#a1bdcb')+'</svg>'
    b=base(310)+text(32,42,'CONTRIBUTION ACTIVITY  /  LAST YEAR',25,gold,700)
    palette=['#102c3b','#17647d','#0797ac','#42d9ed','#f3c86c']; peak=max([d['contributionCount'] for d in days]+[1]); last=''
    for i,w in enumerate(cal['weeks']):
        x=68+i*20
        for d in w['contributionDays']:
            date=datetime.date.fromisoformat(d['date']); row=(date.weekday()+1)%7; n=d['contributionCount']; level=0 if not n else min(4,math.ceil(4*n/peak)); month=date.strftime('%b')
            if month!=last and (i==0 or date.day<=7): b+=text(x,76,month,12,'#a1bdcb');last=month
            b+=f'<g><title>{date}: {n} contributions</title>'+rect(x,88+row*20,16,16,palette[level],r=3)+'</g>'
    for y,label in [(124,'Mon'),(164,'Wed'),(204,'Fri')]:b+=text(20,y,label,12)
    for i,(label,n) in enumerate([('Total contributions',cal['totalContributions']),('Active days',active),('Longest streak (days)',longest)]):
        x=32+i*390;b+=rect(x,237,370,50,'#0b2331','#24576a')+text(x+12,267,label,16,cyan)+text(x+300,267,n,22,gold,700)
    return a,b+'</svg>'
def main():
    user=gql(q,login=U); repos=[]; page=1
    while True:
        batch=api(f'https://api.github.com/users/{U}/repos?type=owner&per_page=100&page={page}');repos.extend(batch)
        if len(batch)<100:break
        page+=1
    languages={}
    for r in repos:
        if r['fork']:continue
        for k,v in api(r['languages_url']).items():languages[k]=languages.get(k,0)+v
    days=[d for w in user['contributionsCollection']['contributionCalendar']['weeks'] for d in w['contributionDays']]
    def recent(n):
        return sum(d['contributionCount'] for d in days if now.date()-datetime.timedelta(days=n-1)<=datetime.date.fromisoformat(d['date'])<=now.date())
    Path('docs/media').mkdir(parents=True,exist_ok=True)
    Path('docs/media/periods.json').write_text(json.dumps({'last7':recent(7),'last30':recent(30),'updated':now.strftime('%Y-%m-%d %H:%M')}))
    a,b=render(user,repos,languages,now.strftime('%Y-%m-%d %H:%M'));Path('assets').mkdir(exist_ok=True);Path('assets/analytics-v9.svg').write_text(a);Path('assets/activity-v9.svg').write_text(b)
if __name__=='__main__':main()
