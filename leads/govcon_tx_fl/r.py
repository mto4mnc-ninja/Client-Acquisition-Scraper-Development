import json,urllib.request
def post(path,body):
    r=urllib.request.Request("https://api.usaspending.gov"+path,data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=120))
qs={"Medevac BAMC":["patient transport","Sam Houston"],"Medevac Moody":["paramedic","Moody"],"E-Spectrum ALCM":["Air Launched Cruise Missile"],"Stratus credentialing":["credentialing support"],"JadeWolf ED":["emergency department physicians"],"Chemtex EPA lab":["environmental laboratory analytical"],"StrategyGen CMS":["plan management compliance"]}
for k,kw in qs.items():
    b={"filters":{"award_type_codes":["A","B","C","D"],"keywords":kw,"time_period":[{"start_date":"2025-10-01","end_date":"2026-12-08"}]},
       "fields":["Award ID","Recipient Name","Award Amount","Start Date","End Date","Awarding Sub Agency","Description"],"limit":15,"sort":"Start Date","order":"desc"}
    try: d=post("/api/v2/search/spending_by_award/",b)
    except Exception as e: print(k,e); continue
    print("\n##",k)
    for x in d["results"][:8]: print("  ",x["Start Date"],x["Recipient Name"][:35],round((x["Award Amount"] or 0)/1e6,2),x["Awarding Sub Agency"][:30],(x["Description"] or "")[:60])
