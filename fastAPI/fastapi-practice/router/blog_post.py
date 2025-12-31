from fastapi import APIRouter, Body,Query
from pydantic import BaseModel
from typing import Optional

router=APIRouter(
    prefix='/blog',
    tags=['blog']
)

class Blog_Model(BaseModel):
    title:str
    content:str
    no_comments:int
    published:Optional[bool]

@router.post('/new/{id}')
def create_blog(blog : Blog_Model,id:int,version:int =1):
    return {
        "id":id,
        "data":blog,
        "vesion":version
    }

@router.post('/new/{id}/comment')
def create_blog(blog : Blog_Model,id:int,comment_id:int=Query(None,
                 title="sdf",
                 description="fdsf"                                         
),content:str=Body(...,min_length=10, max_length=50, regex="^[a-z\s]*$"),v:Optional[list[str]]=Query(None)):
    return {
        "id":id,
        "data":blog,
        "version":v
    }

def required_functionality():
    return {"message":"this is required_functionality"}

