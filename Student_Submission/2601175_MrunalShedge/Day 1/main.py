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
def demo(a:int,b:int):
    return{
        "result":a+b
    }