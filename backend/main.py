from fastapi import FastAPI, UploadFile
import shutil
from rag import ask
# we will be importing like this...
from ingest import ingest

# Whats app from fast api, how called it from app
app = FastAPI()

@app.post("/upload")
# are we calling the upload function ..?
async def upload(file: UploadFile):
    path = f"../data/{file.filename}"
    # with open, what is this doing..?
    with open(path, "wb") as f:
        # shutil -- is used for ..?
        shutil.copyfileobj(file.file, f)

    ingest(path)
    return {'status': "indexed"}

@app.get("/ask")
# so for params as well, we should expect type like the java, ..? and other languages
# what are we doing here with ask, how are we asking the question here ..?
def question(q: str):
    return {"answer": ask(q)}
