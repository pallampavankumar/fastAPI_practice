
from fastapi import FastAPI,APIRouter,status,Response,Depends
from enum import Enum
from typing import Optional
from router.blog_post import required_functionality
router=APIRouter(prefix='/blog', tags=['blogs'])

@router.get("/all")
def blog_all(page=8, pages: Optional[int] = None, req_parameter:dict=Depends(required_functionality)):
    return {
        "message": f"Welcome to {page} page in {pages} pages",
        "req":req_parameter
    }

@router.get("/{id}/all/{comment_id}")
def blog_all_comments(id:int, comment_id:int,valid: bool = True, username: Optional[str] = None):
    return {
        "message": f"welcome to the blog{id} comment {comment_id} valid={valid} username={username}",
    }
@router.get("/{id}", status_code=status.HTTP_404_NOT_FOUND)
def blog(id: int,response: Response):
    if(id>5):
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"message": "Blog not found"}
    else:
        response.status_code = status.HTTP_200_OK
        return {
            "message": f"Welcome to the blog{id}",
        }


class BlogType(str, Enum):
    sunday = "sunday1"
    monday = "monday1"
    tuesday = "tuesday1"


@router.get("/type/{type}")
def blog_type(type: BlogType):
    return {
        "message": f"Welcome to the blog type {type.value}",
    }