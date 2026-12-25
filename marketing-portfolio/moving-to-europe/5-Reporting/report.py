"""Local-only, Python 3.9+. No packages, outbound calls, mail or scheduled posts."""
from pathlib import Path
from datetime import date,timedelta
from urllib.parse import urlencode
from collections import Counter
import json, math, argparse, re
columns='Sessions Organic SearchViews SearchClicks LinkedViews LinkedClicks LandA LandB FileA FileB Enquiries Qualified Booked Held TaxRequests TaxDownloads'.split()
countries=['Portugal','Germany']
def validate(rows):
    if not rows: raise ValueError('No data')
    seen=set()
    for r in rows:
        if set(r)!=set(columns+['Month','Country']): raise ValueError('Use exactly the aggregate schema. No extra fields.')
        period,c=r['Month'],r['Country']
        if c not in countries or not re.fullmatch(r'\d{4}-(0[1-9]|1[0-2])',period):raise ValueError('Country or month')
        if (period,c) in seen:raise ValueError('Repeated country/month')
        seen.add((period,c))
        if any(type(r[k]) is not int or r[k]<0 for k in columns): raise ValueError('Expected nonnegative integer')
        for big,small in [('Sessions','Organic'),('LandA','FileA'),('LandB','FileB'),('Enquiries','Qualified'),('Qualified','Booked'),('Booked','Held'),('TaxRequests','TaxDownloads')]:
            if r[small]>r[big]: raise ValueError(small+' exceeds '+big)
        if r['LandA']+r['LandB']>r['Sessions']:raise ValueError('Landing sessions exceed sessions')
    return rows
def ratio(a,b):
    return f'{100*a/b:.1f}%' if b else 'n/a'
def summary(rows):
    v=Counter({k:sum(r[k] for r in validate(rows)) for k in columns})
    a,b=v['LandA'],v['LandB']
    f,g=v['FileA'],v['FileB']
    warn='Check assignment counts. Interpret cautiously.'
    if a+b:
        z=abs(a-b)/math.sqrt(a+b)
        warn=('HOLD — check allocation and exclusions' if z>=2.576 else 'No allocation flag at this threshold')+f' (z = {z:.2f})'
    return '\n'.join([
        f"- Site sessions {v['Sessions']:,} including {v['Organic']:,} organic",
        f"- Search clicks {v['SearchClicks']:,} on {v['SearchViews']:,} impressions ({ratio(v['SearchClicks'],v['SearchViews'])})",
        f"- LinkedIn outbound clicks {v['LinkedClicks']:,} on {v['LinkedViews']:,} impressions ({ratio(v['LinkedClicks'],v['LinkedViews'])})",
        f"- Checklist download sessions {f+g:,} of {a+b:,} ({ratio(f+g,a+b)})",
        f"- Separate tax guide downloads {v['TaxDownloads']} of {v['TaxRequests']} requesters within 30 days ({ratio(v['TaxDownloads'],v['TaxRequests'])})",
        f"- A {f}/{a} ({ratio(f,a)}) and B {g}/{b} ({ratio(g,b)})",
        '- Allocation screen for a proposed equal split • '+warn,
        f"- Enquiries {v['Enquiries']}, qualified {v['Qualified']} ({ratio(v['Qualified'],v['Enquiries'])}), booked {v['Booked']}, held {v['Held']}",
        f"- Held per qualified {ratio(v['Held'],v['Qualified'])} and attended per booked {ratio(v['Held'],v['Booked'])}",
    ])
def report(rows,month):
    validate(rows)
    subset=[r for r in rows if r['Month']==month]
    if not subset:raise ValueError('Month unavailable')
    txt=['# OFFLINE DEMO   /   '+month,'All example data is fictional. Check cohort maturity, definitions and completeness before any business use.']
    if len(subset)!=2:txt.append('WARNING • country coverage incomplete')
    txt+=['## Combined',summary(subset)]
    for r in sorted(subset,key=lambda t:t['Country']):txt.extend(['## '+r['Country'],summary([r])])
    txt+=['## Review before action','A click is not proof of a download. Check file delivery and missing events. Verify exclusions and deduplication before reading A/B results. A session-level split check is a diagnostic only. Confirm at the actual unit of randomisation. Review lead quality and held meetings separately.','Owner __________________   Decision __________________   Next check __________']
    return '\n\n'.join(txt)+'\n'
def planning(queue,start):
    ics=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Moving to Europe//Internal Review//EN','CALSCALE:GREGORIAN']
    links=['# Proposed links • reserved example domain only','Use a company-approved destination after review. Never put personal data in URLs.']
    seen=set()
    for q in queue:
        if set(q)!={'item','country','status','day'} or q['country'].title() not in countries or q['status'] not in ['draft','in-review','approved','hold'] or not re.fullmatch('[a-z0-9-]{1,24}',q['item']) or type(q['day'])!=int or not 0<=q['day']<=365:raise ValueError('Invalid queue entry')
        c,i,status=q['country'],q['item'],q['status']
        if (c,i) in seen:raise ValueError('Duplicate content item')
        seen.add((c,i))
        day=start+timedelta(days=q['day'])
        if status=='hold':continue
        ics+=['BEGIN:VEVENT',f'UID:{c}-{i}-{start:%Y%m%d}@example.invalid','DTSTAMP:20261225T000000Z',f'DTSTART;VALUE=DATE:{day:%Y%m%d}',f'DTEND;VALUE=DATE:{day+timedelta(days=1):%Y%m%d}',f'SUMMARY:Review only - {c} {i} ({status})','STATUS:TENTATIVE','TRANSP:TRANSPARENT','END:VEVENT']
        if i=='pilot-review':continue
        tags=urlencode(dict(utm_source='linkedin',utm_medium='organic_social',utm_campaign='moving_europe_'+c,utm_content=i))
        links.append(f'- {day} / {status} / {i}   https://example.invalid/{c}/checklist?{tags}')
    return '\r\n'.join(ics+['END:VCALENDAR','']),'\n\n'.join(links)+'\n'
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--input',default='demo.json');p.add_argument('--month')
    p.add_argument('--start',type=date.fromisoformat,default=date(2027,1,11));p.add_argument('--out',default='output')
    args=p.parse_args()
    rows=validate(json.loads(Path(args.input).read_text(encoding='utf8')))
    period=args.month or max(x['Month'] for x in rows)
    cal,links=planning(json.loads(Path('queue.json').read_text(encoding='utf8')),args.start)
    md=report(rows,period)
    path=Path(args.out);path.mkdir(exist_ok=True,parents=True)
    (path/(period+'.md')).write_text(md,encoding='utf8')
    (path/'reviews.ics').write_bytes(cal.encode('utf8'))
    (path/'tracking.md').write_text(links,encoding='utf8')
    print('Local drafts written to',path)

