from fastapi import FastAPI

app = FastAPI(title="NIM Quant Signal Engine")

@app.get("/")
async def root():
    return {"message": "Welcome to NIM Quant Signal Engine"}
