"""Fetch the public flood-insurance records the score uses, from OpenFEMA, into cache/house.json (about 17 MB, not kept in git)."""
import json,os,time,urllib.parse,urllib.request,concurrent.futures as cf
API="https://www.fema.gov/api/open/v3/NfipClaims"
FIELDS="id,occupancyType,numberOfFloorsInTheInsuredBuilding,buildingDescriptionCode,causeOfDamage,ratedFloodZone,yearOfLoss,state,exteriorWaterDepth,buildingDamageAmount,buildingReplacementCost,replacementCostBasis"
WHICH="(occupancyType eq 1 or occupancyType eq 11) and numberOfFloorsInTheInsuredBuilding eq 1 and foundationType eq '1' and exteriorWaterDepth gt 0 and buildingDamageAmount gt 0"
def get(p):
    for _ in range(4):
        try:
            with urllib.request.urlopen(f"{API}?{urllib.parse.urlencode(p)}",timeout=170) as r: return json.load(r)
        except Exception as e: err=e; time.sleep(2)
    raise err
if __name__=="__main__":
    n=get({"$filter":WHICH,"$select":"id","$top":1,"$count":"true"})["metadata"]["count"]
    page=lambda k: get({"$filter":WHICH,"$select":FIELDS,"$top":10000,"$skip":k*10000,"$orderby":"id"})["NfipClaims"]
    with cf.ThreadPoolExecutor(3) as ex: rows={r["id"]:r for p in ex.map(page,range(n//10000+1)) for r in p}
    os.makedirs("cache",exist_ok=True); json.dump(list(rows.values()),open("cache/house.json","w")); print(n,"expected,",len(rows),"fetched")
