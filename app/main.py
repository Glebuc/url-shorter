from fastapi import FastAPI, Body

app = FastAPI()


@app.post("/short_url")
async def generate_shorten_url(long_url:str = Body(embed=True)):
    return None
    

@app.get("/{slug}")
async def redirect_url(slug: str):
    return None