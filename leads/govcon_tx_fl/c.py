import json,urllib.request,collections,re
def post(path,body):
    r=urllib.request.Request("https://api.usaspending.gov"+path,data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=120))
a=json.load(open("awards.json"))
bad=re.compile(r"CONSTRUCT|RENOVAT|REPLACE|REPAIR|INSTALL|DREDG|PURCHASE|ROOF|PAVE|BUILD|DESIGN-BUILD|TYPHOON|HURRICANE|UPGRADE|DEMOLI|MATOC|IDIQ CONSTRUCTION|PROCURE|SUPPLY|SUPPLIES|ACQUISITION OF",re.I)
ancs=re.compile(r"CHENEGA|AKIMA|ASRC|NANA|ARCTIC SLOPE|DOYON|KOOTENAI|SEALASKA|CALISTA|BRISTOL BAY|AHTNA|KOKA|TLINGIT|CIRI|OLGOONIK|ALUTIIQ|AFOGNAK|GOLDBELT|UKPEAGVIK|KONIAG|CHUGACH|BOWHEAD|SAPIENT|LEIDOS|SAIC|BOOZ|AECOM|JACOBS",re.I)
byr=collections.defaultdict(list)
for x in a: byr[x["Recipient Name"]].append(x)
cands={}
for x in a:
    e=x["End Date"] or ""
    if not ("2026-12-08"<=e<="2027-09-30"): continue
    if bad.search(x["Description"] or "") or ancs.search(x["Recipient Name"]): continue
    later=[y for y in byr[x["Recipient Name"]] if (y["End Date"] or "")>"2027-09-30"]
    if later: continue
    cands.setdefault(x["Recipient Name"],x)
print(len(cands))
res=[]
for n,x in cands.items():
    try:
        d=post("/api/v2/search/spending_over_time/",{"group":"fiscal_year","filters":{"recipient_id":x["recipient_id"],"time_period":[{"start_date":"2021-10-01","end_date":"2026-09-30"}]}})
        fy={r["time_period"]["fiscal_year"]:round(r["aggregated_amount"]/1e6,2) for r in d["results"]}
    except Exception as ex: fy={"err":str(ex)[:40]}
    res.append(dict(name=n,state=x["state"],uei=x["Recipient UEI"],award=x["Award ID"],amt=round(x["Award Amount"]/1e6,2),end=x["End Date"],agency=x["Awarding Sub Agency"],desc=(x["Description"] or "")[:90],fy=fy,rid=x["recipient_id"],gid=x["generated_internal_id"]))
json.dump(res,open("cands.json","w"),indent=1)
for r in res: print(r["name"],r["state"],r["amt"],r["end"],r["fy"],r["desc"][:50])
