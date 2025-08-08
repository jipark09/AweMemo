from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

class Memo(BaseModel):
    id: str
    content: str

memos = []

# 메모 읽기
@app.get("/memos")
def read_memo():
    return memos

# 메모 생성
@app.post("/memos")
def create_memo(memo:Memo):
    memos.append(memo)
    return '메모 추가에 성공했습니다.'

# 메모 수정
@app.put("/memos/{memoId}")
def update_memo(memo:Memo):
    for oriMemo in memos:
        if oriMemo.id == memo.id:
            oriMemo.content = memo.content
            return 'Update success😎'   
    return 'No Memo😩'        

@app.delete("/memos/{memoId}")
def delete_memo(memoId):
    for index, oriMemo in enumerate(memos):
        if oriMemo.id == memoId:
            memos.pop(index)
            return 'Delete success😎'   
    return 'No Memo😩' 

app.mount("/", StaticFiles(directory='.', html=True), name='static')