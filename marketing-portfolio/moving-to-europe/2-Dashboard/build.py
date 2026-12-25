"""Rebuild the demonstration PBIP with embedded non-personal aggregates. Python 3.9+."""
from pathlib import Path
import os, json, sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'5-Reporting'))
from report import validate
rows=validate(json.loads((base.parent/'5-Reporting/demo.json').read_text()))
dest=base/'PowerBI'
rep=dest/'Move.Report';mod=dest/'Move.SemanticModel';de=rep/'definition'
def save(p,obj):
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def obj(part,**values):
    return {'$schema':'https://developer.microsoft.com/json-schemas/fabric/item/'+part+'/schema.json',**values}
save(dest/'Move.pbip',obj('pbipProperties/1.0.0',version='1.0',artifacts=[{'report':{'path':'Move.Report'}}],settings={'enableAutoRecovery':True}))
save(rep/'definition.pbir',obj('report/definitionProperties/2.0.0',version='4.0',datasetReference={'byPath':{'path':'../Move.SemanticModel'}}))
save(mod/'definition.pbism',dict(version='1.0',settings={}))
save(de/'version.json',obj('report/definition/versionMetadata/1.0.0',version='2.0.0'))
save(de/'report.json',obj('report/definition/report/2.1.0',themeCollection={'baseTheme':{'name':'CY24SU10','reportVersionAtImport':'5.59','type':'SharedResources'}}))
fields=list(rows[0]);dimensions=['Month','Country']
sums=['Site sessions','Organic sessions','Search impressions','Search clicks','LinkedIn impressions','LinkedIn link clicks','Sessions A','Sessions B','Downloads A','Downloads B','Total enquiries','Qualified leads','Consults booked','Consults held','Tax guide requests','Tax guide downloads']
measures={name:('SUM(Moves['+field+'])','#,0') for name,field in zip(sums,fields[2:])}
measures.update({'Landing sessions':('[Sessions A] + [Sessions B]','#,0'),'Checklist downloads':('[Downloads A] + [Downloads B]','#,0')})
for title,num,den in [('Organic share','Organic sessions','Site sessions'),('Search CTR','Search clicks','Search impressions'),('LinkedIn CTR','LinkedIn link clicks','LinkedIn impressions'),('Download rate','Checklist downloads','Landing sessions'),('Rate A','Downloads A','Sessions A'),('Rate B','Downloads B','Sessions B'),('Qualification rate','Qualified leads','Total enquiries'),('Booking rate','Consults booked','Qualified leads'),('Held per qualified','Consults held','Qualified leads'),('Tax guide download rate','Tax guide downloads','Tax guide requests'),('Attendance rate','Consults held','Consults booked')]:
    measures[title]=(f'DIVIDE([{num}], [{den}])','0.0%')
measures['Split check z']=('DIVIDE(ABS([Sessions A] - [Sessions B]), SQRT([Landing sessions]))','0.00')
measures['Review status']=('IF([Landing sessions] = 0, "No test data", IF([Split check z] >= 2.576, "Check split", "Review quality"))',None)
types=', '.join(f+' = '+('text' if f in dimensions else 'Int64.Type') for f in fields)
datarows=',\n'.join('{'+', '.join(json.dumps(r[f]) for f in fields)+'}' for r in rows)
m='let\n  Demo = #table(type table ['+types+'], {\n'+datarows+'\n  })\nin\n  Demo'
table=dict(name='Moves',columns=[dict(name=f,dataType='string' if f in dimensions else 'int64',sourceColumn=f,summarizeBy='none',isHidden=f not in dimensions) for f in fields],partitions=[{'name':'Demo','mode':'import','source':{'type':'m','expression':m.splitlines()}}],measures=[dict(name=k,expression=v,**({'formatString':fs} if fs else {})) for k,(v,fs) in measures.items()])
save(mod/'model.bim',dict(name='Move',compatibilityLevel=1600,model=dict(culture='en-US',sourceQueryCulture='en-US',defaultPowerBIDataSourceVersion='powerBI_V3',tables=[table])))
def lit(v):
    val=('true' if v else 'false') if type(v)==bool else (str(v)+'D' if type(v)==int else "'"+v.replace("'","''")+"'")
    return {'expr':{'Literal':{'Value':val}}}
def color(s):return {'solid':{'color':lit(s)}}
def props(**k):return [{'properties':k}]
def project(name):
    assert name in dimensions or name in measures
    kind='Column' if name in dimensions else 'Measure'
    return dict(field={kind:{'Expression':{'SourceRef':{'Entity':'Moves'}},'Property':name}},queryRef='Moves.'+name,nativeQueryRef=name)
def vis(t,label,fields,x,y,w,h,accent='#0B5555'):
    global j
    j+=1
    name='%020x'%(1000*page+j)
    q={'Values':{'projections':[project(f) for f in fields]}}
    fmt={}
    if t=='card':
        fmt=dict(categoryLabels=props(show=lit(False)),labels=props(color=color(accent),fontSize=lit(21),labelDisplayUnits=lit(0)))
    elif t=='slicer':fmt=dict(data=props(mode=lit('Dropdown')),header=props(show=lit(False)))
    elif t!='tableEx':
        q={'Category':{'projections':[project(fields[0])]},'Y':{'projections':[project(f) for f in fields[1:]]}}
        axis=props(showAxisTitle=lit(False),fontSize=lit(9))
        fmt=dict(categoryAxis=axis,valueAxis=axis,legend=props(show=lit(len(fields)>2),position=lit('Bottom')),dataPoint=props(defaultColor=color(accent)))
        if len(fields)>2:fmt.pop('dataPoint')
    decor=dict(title=props(show=lit(True),fontSize=lit(11),text=lit(label),fontColor=color('#123D3C')),background=props(show=lit(True),color=color('#FFFEF9'),transparency=lit(0)),border=props(show=lit(False)))
    v=dict(visualType=t,query={'queryState':q},visualContainerObjects=decor)
    if fmt:v['objects']=fmt
    if 'Category' in q and fields[0]=='Month':
        v['query']['sortDefinition']={'sort':[{'field':project('Month')['field'],'direction':'Ascending'}]}
    save(folder/'visuals'/name/'visual.json',obj('report/definition/visualContainer/2.0.0',name=name,position=dict(x=x,y=y,width=w,height=h,z=j*1000,tabOrder=j*1000),visual=v))
pages=[
('Acquisition',['Site sessions','Organic sessions','Search clicks','Search CTR','LinkedIn CTR'],
('lineChart','Visits to country pages',['Month','Site sessions','Organic sessions']),
('clusteredColumnChart','LinkedIn outbound clicks',['Month','LinkedIn link clicks']),
['Country','Month','Site sessions','Organic sessions','Search impressions','Search clicks','Search CTR','LinkedIn impressions','LinkedIn link clicks','LinkedIn CTR']),
('Checklist test',['Landing sessions','Checklist downloads','Tax guide requests','Tax guide downloads','Review status'],
('clusteredColumnChart','Delivery rate by version',['Month','Rate A','Rate B']),
('clusteredColumnChart','Session split by country',['Country','Sessions A','Sessions B']),
['Country','Month','Sessions A','Downloads A','Rate A','Sessions B','Downloads B','Rate B','Download rate','Tax guide download rate','Split check z','Review status']),
('Consultations',['Total enquiries','Qualified leads','Consults booked','Consults held','Held per qualified'],
('clusteredColumnChart','Enquiries by month of first contact',['Month','Total enquiries','Qualified leads']),
('lineChart','Held per qualified within 30 days',['Month','Held per qualified']),
['Country','Month','Total enquiries','Qualified leads','Qualification rate','Consults booked','Booking rate','Consults held','Attendance rate','Held per qualified'])]
order=[]
for page,(title,cards,left,right,grid) in enumerate(pages,1):
    j=0;pid='%020x'%page;order.append(pid);folder=de/'pages'/pid
    save(folder/'page.json',obj('report/definition/page/2.0.0',name=pid,displayName='DEMO  /  '+title,displayOption='FitToPage',height=800,width=1340,objects=dict(background=props(color=color('#E5EFEA'),transparency=lit(0)))))
    vis('slicer','SIMULATED DATA    /    '+title+'    /    Destination',['Country'],20,16,750,78)
    vis('slicer','Month   •   May to October 2026',['Month'],784,16,536,78)
    for slot,measure in enumerate(cards):vis('card',measure,[measure],20+263*slot,108,248,100,'#A13621' if slot==4 else '#0B5555')
    vis(*left,20,222,643,274)
    vis(*right,677,222,643,274,'#A13621')
    vis('tableEx',('Check allocation when z reaches 2.576    /    Indicative only' if page==2 else 'Monthly detail    /    Synthetic figures for discussion'),grid,20,510,1300,272)
save(de/'pages/pages.json',obj('report/definition/pagesMetadata/1.0.0',pageOrder=order,activePageName=order[0]))
print('Built',len(order),'pages and',len(measures),'measures.')

