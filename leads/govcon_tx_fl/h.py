import json,urllib.request,csv
def post(path,body):
    r=urllib.request.Request("https://api.usaspending.gov"+path,data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=120))
c={x["name"]:x for x in json.load(open("cands.json"))}
names=[r[0] for r in csv.reader(open("/home/user/Client-Acquisition-Scraper-Development/leads/govcon_tx_fl/tx_fl_govcon_leads_2026-12.csv"))][1:]
out={}
for n in names:
    rid=c[n]["rid"]; tp=[{"start_date":"2007-10-01","end_date":"2026-09-30"}]
    f={"recipient_id":rid,"time_period":tp}
    t=post("/api/v2/search/spending_over_time/",{"group":"fiscal_year","filters":f})
    yrs=[r["time_period"]["fiscal_year"] for r in t["results"] if r["aggregated_amount"]>0]
    tot=sum(r["aggregated_amount"] for r in t["results"])
    nai=post("/api/v2/search/spending_by_category/naics/",{"filters":f,"limit":5})
    ag=post("/api/v2/search/spending_by_category/awarding_agency/",{"filters":f,"limit":5})
    try: rec=json.load(urllib.request.urlopen("https://api.usaspending.gov/api/v2/recipient/"+rid+"/",timeout=60))
    except Exception: rec={}
    loc=rec.get("location") or {}
    out[n]=dict(first=min(yrs) if yrs else None,total=round(tot/1e6,1),
      naics=[(x["code"],x["name"],round(x["amount"]/1e6,1)) for x in nai["results"]],
      agencies=[(x["name"],round(x["amount"]/1e6,1)) for x in ag["results"]],
      city=loc.get("city_name"),parent=(rec.get("parent_name")),btypes=rec.get("business_types"))
    print(n,out[n]["first"],out[n]["total"],loc.get("city_name"),out[n]["naics"][:3],flush=True)
json.dump(out,open("hist.json","w"),indent=1)
