import openpyxl, json, sys, re
up='/mnt/user-data/uploads/'
S=up+'387e5979-2024-25-SalarySurvey-Single-College-FINAL_2.xlsx'
M=up+'948f1fd8-2024-25-SalarySurvey-Multi-College-FINAL_3.xlsx'
def num(v):
    if isinstance(v,(int,float)): return float(v)
    if isinstance(v,str):
        s=re.sub(r'[,$\s]','',v)
        try: return float(s)
        except: return None
    return None
def load(path):
    wb=openpyxl.load_workbook(path,data_only=True,read_only=True)
    out={}
    for ws in wb.worksheets:
        m=re.match(r'(\d+)\.',ws.title)
        if not m: continue
        pos=int(m.group(1))
        rows=[r for r in ws.iter_rows(max_row=1000,max_col=95,values_only=True)]
        hdr=rows[0]
        def idx(name):
            for i,h in enumerate(hdr):
                if h and name.lower() in str(h).lower(): return i
            return None
        ib=idx('Total Value of Benefits'); ia=idx('Total Amount Of Allowances')
        recs=[]
        for r in rows[1:]:
            if not r or not r[1] or not str(r[1]).strip(): continue
            base=num(r[3]); 
            if not base or base<20000: continue
            woL=num(r[5]); wd=num(r[6]); wdL=num(r[8])
            top=max([x for x in [base,woL,wd,wdL] if x] )
            recs.append(dict(d=str(r[1]).strip(),t=str(r[2] or '').strip(),base=base,top=top,
              ben=num(r[ib]) if ib is not None else None, allw=num(r[ia]) if ia is not None else None))
        out[pos]=dict(title=hdr[2],recs=recs)
    return out
s=load(S); m=load(M)
json.dump({'s':s,'m':m},open('/home/claude/work/raw.json','w'))
for k,v in m.items():
    y=[r for r in v['recs'] if 'Yosemite' in r['d']]
    print('M',k,len(v['recs']),v['title'][:60],y)
for k,v in s.items(): print('S',k,len(v['recs']),v['title'][:60])
