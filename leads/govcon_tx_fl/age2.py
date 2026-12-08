import json,urllib.request,csv
def req(path,body=None):
    r=urllib.request.Request("https://api.usaspending.gov"+path,data=json.dumps(body).encode() if body else None,headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=120))
rows=list(csv.DictReader(open("/home/user/Client-Acquisition-Scraper-Development/leads/govcon_tx_fl/tx_fl_govcon_leads_2026-12.csv")))
cands={c["name"]:c for c in json.load(open("cands.json"))}
out=[]
for r in rows:
    uei=r["UEI"]; rid=cands[r["Company"]]["rid"]
    f={"award_type_codes":["A","B","C","D"],"recipient_search_text":[uei],"time_period":[{"start_date":"2007-10-01","end_date":"2026-12-07"}]}
    d=req("/api/v2/search/spending_by_award/",{"filters":f,"fields":["Award ID","Start Date","Award Amount"],"sort":"Start Date","order":"asc","limit":1,"page":1})
    first=d["results"][0]["Start Date"] if d["results"] else "?"
    c=req("/api/v2/search/spending_by_award_count/",{"filters":f})["results"]["contracts"]
    try:
        p=req(f"/api/v2/recipient/{rid}/?year=all")
        bt=[b for b in p.get("business_types",[]) if any(k in b for k in ["8a","sdvo","woman","hubzone","veteran","disadvantaged","small"])]
        city=(p.get("location") or {}).get("city_name")
        parent=p.get("parent_name")
    except Exception as e: bt,city,parent=["err"],None,None
    out.append(dict(name=r["Company"],state=r["State"],city=city,first=first,contracts=c,types=bt,parent=parent))
    print(r["Company"],"|",city,"|",first,"|",c,"|",parent,"|",",".join(bt))
json.dump(out,open("age.json","w"),indent=1)
