from fastapi import FastAPI,HTTPException

app = FastAPI()

posts={
    1:{"Title":"GG","content":"GoodGame!!!!"},
    2:{"Title":"FastAPI Tutorial","content":"Learning FastAPI fundamentals"},
    3:{"Title":"Python Tips","content":"Useful Python programming tips"},
    4:{"Title":"Web Development","content":"Building modern web applications"},
    5:{"Title":"REST API Design","content":"Best practices for API design"}
}

@app.get("/Hello")
def Hello():
    return {"message":"Hello World!!!!!"}
@app.get("/POSTS")
def get_all_posts(limit: int = None):
    if limit:
        return list(posts.values())[:limit]
    return posts

@app.get("/POSTS/{id}")
def getposts(id: int):
    if id not in posts:
        raise HTTPException(status_code=404,detail="Post Not Found!!")
    return posts.get(id)