from fastapi import FastAPI
from db import models
from db.database import engine
from routers import user,post,comment
from fastapi.staticfiles import StaticFiles
from auth import authentication
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.include_router(user.router)
app.include_router(post.router) 
app.include_router(comment.router) 
app.include_router(authentication.router)
@app.get("/")
def root():
    return "Hello world"


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # or ["*"] for all origins (not recommended for production)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(engine)
app.mount("/images", StaticFiles(directory="images"), name="images")