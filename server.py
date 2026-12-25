from pathlib import Path
from fastapi import FastAPI,Request
from fastapi.responses import HTMLResponse,FileResponse
import uvicorn

app = FastAPI()
INBOX = Path("inbox")
INBOX.mkdir(exist_ok=True)
OUTBOX = Path("outbox")
OUTBOX.mkdir(exist_ok = True)
NOTE = Path("note.txt")

 
@app.get("/")
def home():
    return FileResponse("index.html")

@app.get("/hello")
def hello():
    return HTMLResponse("Hi BOSS")


@app.put("/upload/{name}")
async def upload(name:str,request:Request):
     data = await request.body()
     target = INBOX / Path(name).name
     number  = 1
     while target.exists():
           target = INBOX/f"{Path(name).stem}({number}){Path(name).suffix}"
           number +=1 
           
 
     target.write_bytes(data)
     return {"saved": name}


@app.get("/files")
def files():
    return[p.name for p in OUTBOX.iterdir() if p.is_file()]

@app.get("/download/{name}")
def download(name:str):
    return FileResponse(OUTBOX/ Path(name).name,filename = name)

@app.get("/text")
def read_text() :
     return {"text": NOTE.read_text(encoding="utf-8") if NOTE.exists() else ""}

@app.put("/text")
async def save_text(request : Request):

    NOTE.write_bytes(await request.body())
    return {"ok": True}



    
uvicorn.run(app, host="127.0.0.1", port = 8765)

