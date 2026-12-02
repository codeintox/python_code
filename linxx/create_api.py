from fastapi import FastAPI
from real_cpu import sys_health

app = FastAPI(title="System Metric Api")

@app.get("/Hello")
def Hello():
    return {"Message1" : "This is for api data"}

@app.get("/sys_metric")
def sys_metric():
   return sys_health()



