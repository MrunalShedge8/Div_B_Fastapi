from fastapi import FastAPI
app=FastAPI()

@app.get("/greet")
def test():
    return{
        "message":"server is running"
    }

@app.get("/health")
def health_check():
    return {"Health": "Health is healthy"}

@app.post("/")
def trial(a,b):
    return{
        "result":a+b
    }