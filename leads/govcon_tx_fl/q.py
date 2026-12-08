import json,urllib.request,sys
def post(path,body):
    r=urllib.request.Request("https://api.usaspending.gov"+path,data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=120))
out=[]
for st in ["TX","FL"]:
  for page in range(1,11):
    b={"filters":{"award_type_codes":["A","B","C","D"],
      "recipient_locations":[{"country":"USA","state":st}],
      "recipient_type_names":["small_business"],
      "time_period":[{"start_date":"2021-10-01","end_date":"2026-12-07"}],
      "award_amounts":[{"lower_bound":1000000,"upper_bound":30000000}]},
      "fields":["Award ID","Recipient Name","Recipient UEI","Award Amount","Start Date","End Date","Awarding Agency","Awarding Sub Agency","Description","generated_internal_id","recipient_id"],
      "sort":"Award Amount","order":"desc","limit":100,"page":page}
    d=post("/api/v2/search/spending_by_award/",b)
    for x in d["results"]: x["state"]=st; out.append(x)
    if not d["page_metadata"]["hasNext"]: break
json.dump(out,open("awards.json","w"))
print(len(out))
