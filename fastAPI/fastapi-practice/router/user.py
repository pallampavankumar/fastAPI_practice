from fastapi import APIRouter, Depends

from auth.oauth2 import get_current_user
from db.database import get_db
from schemas import UserBase, UserDisplay
from sqlalchemy.orm import Session
from db import db_user

router= APIRouter(
    prefix='/user',
    tags=['user']
)

#creat user
@router.post('/',response_model=UserDisplay)
def create_user(request: UserBase, db:Session=Depends(get_db)):
    return db_user.create_user(db, request)
#Read all users
@router.get('/all', response_model=list[UserDisplay])
def get_all_users(db:Session=Depends(get_db),current_user: UserBase =Depends(get_current_user)):
    return db_user.get_all_users(db)

#Read user by id
@router.get('/{id}', response_model=UserDisplay)
def get_user(id:int,db:Session=Depends(get_db),current_user: UserBase =Depends(get_current_user)):
    return db_user.get_user(id,db)
#update user
@router.post('/{id}/update')
def update_user(id:int,request: UserBase, db:Session=Depends(get_db),current_user: UserBase =Depends(get_current_user)):
    return db_user.update_user(id, request, db)
#delete user
@router.delete('/{id}/delete')
def delete_user(id:int, db:Session=Depends(get_db),current_user: UserBase =Depends(get_current_user)):
    return db_user.delete_user(id, db)