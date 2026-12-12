# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import http.client,ssl,os
from urllib.parse import urlsplit,urlencode
def origin(s):
    if not isinstance(s,str) or len(s)>1000 or any(ord(c)<=32 or ord(c)==127 for c in s) or "\\" in s:raise ValueError("invalid origin")
    p=urlsplit(s)
    if p.scheme not in ("http","https") or not p.hostname or p.username is not None or p.password is not None or p.path not in ("","/") or p.query or p.fragment:raise ValueError("root origin required")
    if p.scheme=="http" and p.hostname not in ("127.0.0.1","::1"):raise ValueError("HTTPS required")
    return p.scheme,p.hostname,p.port if p.port is not None else 443 if p.scheme=="https" else 80
def request(url,path,body=None,token=None,timeout=10):
    scheme,host,port=origin(url);headers={"Accept":"application/json","Accept-Encoding":"identity","Connection":"close"}
    if token:
        if not isinstance(token,str) or len(token)>4096 or not token.isascii() or any(ord(c)<=32 or ord(c)==127 for c in token):raise ValueError("invalid token")
        headers["Authorization"]="Bearer "+token
    conn=http.client.HTTPSConnection(host,port,context=ssl.create_default_context(),timeout=timeout) if scheme=="https" else http.client.HTTPConnection(host,port,timeout=timeout)
    try:
        if body is not None:headers["Content-Type"]="application/json";payload=json.dumps(body,allow_nan=False).encode("utf-8")
        else:payload=None
        conn.request("POST" if payload is not None else "GET",path,body=payload,headers=headers)
        r=conn.getresponse()
        if r.status!=200 or r.getheader("Content-Encoding","identity").lower()!="identity":raise ValueError("request refused")
        b=r.read(2097153)
        if len(b)>2097152:raise ValueError("response limit")
        return json.loads(b.decode("utf-8"))
    finally:conn.close()
import statistics,time
def plan(d):
    model=text(d["model"],200);prompt=text(d["prompt"],2000);n=num(d["max_tokens"],1,256);r=num(d["repeats"],1,5)
    return {"model":model,"prompt":prompt,"stream":False,"options":{"num_predict":n}},r
def summary(values):
    out=[]
    for x in values:
        if x.get("done") is not True:raise ValueError("incomplete run")
        n=num(x["eval_count"],0,10000);t=num(x["eval_duration"],1,10**15);p=num(x["prompt_eval_count"],0,1000000);pt=num(x["prompt_eval_duration"],1,10**15)
        out.append({"generation_tokens":n,"generation_tokens_per_second":n*1e9/t,"prompt_tokens":p,"prompt_tokens_per_second":p*1e9/pt})
    return {"samples":out,"median_generation_tokens_per_second":statistics.median(x["generation_tokens_per_second"] for x in out),"median_prompt_tokens_per_second":statistics.median(x["prompt_tokens_per_second"] for x in out)}
def run(d):
    _,n=plan(d);values=rows(d["fixture"],5)
    if len(values)!=n:raise ValueError("repeat mismatch")
    return dict(summary(values),source="fixture")
def live(d,url):
    body,n=plan(d);token=os.environ.get("OLLAMA_ACCESS_TOKEN");results=[]
    for _ in range(n):results.append(request(url,"/api/generate",body,token=token,timeout=90))
    return dict(summary(results),source="authorized_inference")
