import os,sys,json,urllib.request
u=os.getenv("MARKETINTEL_API_URL","https://marketintel-v12-o4qc.onrender.com").rstrip("/");t=os.getenv("MARKETINTEL_API_TOKEN","")
if not t:sys.exit("Required secret MARKETINTEL_API_TOKEN missing")
r=urllib.request.Request(u+"/api/consumer/reviews/run",data=b"{}",headers={"Authorization":"Bearer "+t,"Content-Type":"application/json"},method="POST")
try:
 with urllib.request.urlopen(r,timeout=120) as x:print(json.dumps(json.loads(x.read())))
except Exception as e:print("VOC scheduled review failed:",e,file=sys.stderr);sys.exit(1)
