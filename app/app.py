from fastapi import FastAPI,HTTPException, File, UploadFile, Form, Depends
from app.schemas import createPost
from app.db import create_db_and_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app : FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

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

@app.post("/posts")
def creat_post(post : createPost):
    posts[max(posts.keys())+1] = {"title":post.title, "content" : post.content}
    return posts
