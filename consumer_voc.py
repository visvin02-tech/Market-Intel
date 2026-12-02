import os,sqlite3,json,re,hashlib
from datetime import datetime,timezone
from fastapi import APIRouter,HTTPException
from pydantic import BaseModel,Field
router=APIRouter(prefix="/api/consumer",tags=["VOC"])
URL=os.getenv("DATABASE_URL","");PATH=os.getenv("MARKETINTEL_DB","marketintel_v12.db")
def db():
 if URL:
  import psycopg
  from psycopg.rows import dict_row
  c=psycopg.connect(URL,sslmode="require",row_factory=dict_row)
  c.execute("CREATE TABLE IF NOT EXISTS voc_testimony(id BIGSERIAL PRIMARY KEY,created_at TEXT,category TEXT,tag TEXT,statement TEXT,source TEXT,consent BOOLEAN,hash TEXT UNIQUE)")
  c.execute("CREATE TABLE IF NOT EXISTS voc_problems(id BIGSERIAL PRIMARY KEY,created_at TEXT,category TEXT,tag TEXT,statement TEXT,n INTEGER,evidence TEXT,version INTEGER)")
  c.execute("CREATE TABLE IF NOT EXISTS voc_tasks(id BIGSERIAL PRIMARY KEY,created_at TEXT,task TEXT,status TEXT)")
  return c,True
 c=sqlite3.connect(PATH);c.row_factory=sqlite3.Row
 c.executescript("CREATE TABLE IF NOT EXISTS voc_testimony(id INTEGER PRIMARY KEY,created_at TEXT,category TEXT,tag TEXT,statement TEXT,source TEXT,consent INTEGER,hash TEXT UNIQUE);CREATE TABLE IF NOT EXISTS voc_problems(id INTEGER PRIMARY KEY,created_at TEXT,category TEXT,tag TEXT,statement TEXT,n INTEGER,evidence TEXT,version INTEGER);CREATE TABLE IF NOT EXISTS voc_tasks(id INTEGER PRIMARY KEY,created_at TEXT,task TEXT,status TEXT);")
 return c,False
def q(c,pg,s,p=()):return c.execute(s.replace("?","%s") if pg else s,p)
def time():return datetime.now(timezone.utc).isoformat()
def scrub(s):
 s=re.sub(r"(?i)\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b","[email redacted]",s)
 return re.sub(r"(?<!\w)(?:\+?\d[\d ()-]{8,}\d)(?!\w)","[phone redacted]",s).strip()
class Voc(BaseModel):
 category:str;problem_tag:str;statement:str=Field(min_length=12,max_length=4000);source:str="VOC";consent:bool=False
@router.post("/testimony")
def capture(x:Voc):
 if not x.consent:raise HTTPException(400,"Explicit consent required.")
 s=scrub(x.statement);h=hashlib.sha256((x.category+x.problem_tag+s+x.source).encode()).hexdigest();c,pg=db()
 try:q(c,pg,"INSERT INTO voc_testimony(created_at,category,tag,statement,source,consent,hash) VALUES(?,?,?,?,?,?,?)",(time(),x.category,x.problem_tag.lower(),s,x.source,True,h));c.commit()
 except Exception as e:
  c.rollback();c.close()
  if "unique" in str(e).lower():return {"status":"duplicate"}
  raise
 c.close();return {"status":"captured","hash":h,"PII":"contact-like strings scrubbed"}
@router.post("/reviews/run")
def review():
 c,pg=db();groups=q(c,pg,"SELECT category,tag,COUNT(*) n FROM voc_testimony GROUP BY category,tag HAVING COUNT(*)>=3").fetchall();out=[];t=time()
 for g in groups:
  rows=q(c,pg,"SELECT id,statement FROM voc_testimony WHERE category=? AND tag=? ORDER BY id",(g["category"],g["tag"])).fetchall();ids=[r["id"] for r in rows];ev=json.dumps(ids)
  prior=q(c,pg,"SELECT evidence,version FROM voc_problems WHERE category=? AND tag=? ORDER BY id DESC LIMIT 1",(g["category"],g["tag"])).fetchone()
  if prior and prior["evidence"]==ev:continue
  v=prior["version"]+1 if prior else 1
  stmt=f"Testimony-observed candidate: respondents in {g['category']} context describe '{g['tag']}'. Evidence-linked; validate verbatim accounts and counterexamples before prioritization."
  q(c,pg,"INSERT INTO voc_problems(created_at,category,tag,statement,n,evidence,version) VALUES(?,?,?,?,?,?,?)",(t,g["category"],g["tag"],stmt,g["n"],ev,v))
  for r in rows[:5]:
   task="Review verbatim testimony/counterexamples: "+r["statement"][:350]
   if not q(c,pg,"SELECT id FROM voc_tasks WHERE status='OPEN' AND task=?",(task,)).fetchone():q(c,pg,"INSERT INTO voc_tasks(created_at,task,status) VALUES(?,?,?)",(t,task,"OPEN"))
  out.append({"tag":g["tag"],"sample_count":g["n"],"evidence_ids":ids,"version":v})
 c.commit();c.close();return {"reviewed_at":t,"updated":out,"claim_limit":"Sample testimony only; no prevalence inference; no technical/competitor problem claims."}
@router.get("/problem-statements")
def problems():
 c,pg=db();r=q(c,pg,"SELECT * FROM voc_problems ORDER BY id DESC LIMIT 100").fetchall();c.close();return {"items":[dict(x) for x in r]}
@router.get("/research-queue")
def tasks():
 c,pg=db();r=q(c,pg,"SELECT * FROM voc_tasks WHERE status='OPEN' ORDER BY id DESC LIMIT 100").fetchall();c.close();return {"open_internal_tasks":[dict(x) for x in r]}
