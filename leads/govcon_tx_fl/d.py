import json,urllib.request
def post(path,body):
    r=urllib.request.Request("https://api.usaspending.gov"+path,data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=120))
firms={"STRATEGYGEN CO":"EKSBFFNJ5739","AZURA CONSULTING LLC":"DYF6V8HC62E3","CHEMTEX ENVIRONMENTAL LABORATORY, INC.":"TH96VNRTSGY4","JADE WOLF OPERATIONS, LLC":"VGAXCFAAF3L5","STRATUS FEDERAL SOLUTIONS LLC":"RVMPAZ5E5UJ1","E-SPECTRUM TECHNOLOGIES, INC.":"Z24LGXJB8L95","UNITED MEDEVAC SOLUTIONS, INC.":"YYRDA69L6H56"}
F=["Award ID","Recipient Name","Award Amount","Start Date","End Date","Awarding Sub Agency","Description","Last Modified Date","generated_internal_id"]
out={}
for n,uei in firms.items():
    res=[]
    for codes in (["A","B","C","D"],["IDV_A","IDV_B","IDV_B_A","IDV_B_B","IDV_B_C","IDV_C","IDV_D","IDV_E"]):
        b={"filters":{"award_type_codes":codes,"recipient_search_text":[uei],"time_period":[{"start_date":"2015-10-01","end_date":"2026-12-08"}]},"fields":F,"limit":100,"page":1,"sort":"End Date","order":"desc"}
        try: d=post("/api/v2/search/spending_by_award/",b); res+= [dict(x,kind="IDV" if codes[0].startswith("IDV") else "contract") for x in d["results"]]
        except Exception as e: print(n,e)
    out[n]=res
    act=[x for x in res if (x["End Date"] or "")>="2026-12-08"]
    new=[x for x in res if (x["Start Date"] or "")>="2025-10-01"]
    print("\n##",n,"| awards:",len(res),"| active:",len(act),"| started since Oct-2025:",len(new))
    for x in act: print("  ACTIVE",x["kind"],x["Award ID"],round((x["Award Amount"] or 0)/1e6,2),x["Start Date"],"->",x["End Date"],x["Awarding Sub Agency"],(x["Description"] or "")[:70])
    for x in new:
        if x not in act: print("  NEW",x["kind"],x["Award ID"],round((x["Award Amount"] or 0)/1e6,2),x["Start Date"],"->",x["End Date"],(x["Description"] or "")[:60])
json.dump(out,open("detail7.json","w"),indent=1)
